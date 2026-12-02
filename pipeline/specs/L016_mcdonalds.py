"""Long-form L016 (business breakdown): How McDonald's really makes money.

Sources (checked 2026-12-02). McDonald's fiscal year = calendar year. Dollar figures in $ millions unless noted.
  [K25] McDonald's Form 10-K for 2025 (filed Feb 24, 2026):
        revenues 2025: franchised restaurants $16,548 (rents $10,442, royalties $6,018, initial fees $88), sales by
        Company-owned and operated restaurants $9,690, other revenues $647, total $26,885; franchised sales $129,675
        (conventional franchised $93,761; US $51,946); US franchised revenues $7,371;
        restaurant margins: franchised $13,930 (= franchised revenues less franchised occupancy $2,618), Company-
        operated $1,422 (sales less food & paper $3,006, payroll & benefits $2,905, occupancy & other $2,358);
        "Franchised margins represented approximately 90% of restaurant margin dollars"; US Company-operated
        margins $360 vs $417 (-14%), "ongoing inflationary cost pressures";
        restaurants at year end 45,356: conventional franchised 22,570, developmental licensed 9,675, foreign
        affiliated 11,072 (affiliates "primarily China and Japan"), Company-owned and operated 2,039; "approximately
        95%" franchised (US 95%); US restaurants 13,706;
        over 150,000 Company employees; "over two million" people work in franchised restaurants;
        "owned approximately 56% of the land and approximately 80% of the buildings for restaurants in its
        consolidated markets"; property & equipment at cost: land $8,169, buildings on owned land $22,202,
        buildings on leased land $15,506, equipment/signs/seating $2,954, other $459 = $49,290; net $28,241;
        total assets $59,515; franchise arrangements generally 20 years, at the end McDonald's "maintains control of
        the underlying real estate and building" and can re-sign, pick a different franchisee or close;
        franchisees generally pay property taxes, insurance and site maintenance; minimum rent payments due under
        existing conventional franchise arrangements: 2026 $3,045, total $31,451; restaurant leases generally 20
        years; long-term debt $39,973; interest expense $1,582; operating income $12,393; net income $8,563;
        risk factor: success "relies to a large degree on the financial success and cooperation of our
        franchisees".
  [K22] McDonald's 10-K for 2022: rents 2020/2021/2022 $6,844.7 / $8,381.1 / $9,045.7; Company-operated sales
        2021/2022 $9,787 / $8,748.
  [K20] McDonald's 10-K for 2020: 2019 -> 2020 Company-operated sales $9,421 -> $8,139; franchised revenues
        $11,656 -> $10,726; rents $7,500.2 -> $6,844.7; franchised margins $9,455 -> $8,519; Company-operated
        margins $1,660 -> $1,158. [K25] rents 2023/2024 $9,840 / $10,017; Company-operated sales 2023/2024
        $9,742 / $9,782.
  [RD]  Restaurant Dive (Sept 22, 2023): royalty for new US franchised restaurants raised from 4% to 5% from
        Jan 1, 2024 (not for existing operators re-signing; applies to new restaurants, relocations, some sales).
  [FDD] McDonald's Franchise Disclosure Document as summarised by Entrepreneur (data as of Jul 31, 2024) and
        Franchise Chatter (2026 FDD review): initial franchise fee $45,000; advertising "not less than 4%" of gross
        sales; 20-year term. (Secondary summaries of the FDD; McDonald's own site blocks automated fetches.)
  [CNBC] CNBC (May 21, 2024, before the June 25 launch): the National Owners Association, a franchisee group, said
        the $5 meal deal could not be sustained without company investment. Fortune (Sept 2, 2025): Extra Value
        Meals from Sept 8, 2025, 15% less than buying items separately; $5 Meal Deal launched June 2024.
  [Q325] McDonald's Q3 2025 earnings call (Nov 5, 2025; transcript via The Motley Fool): CFO Ian Borden: "a
        minimum discount level of 15%, and we're co-investing half of that reduction"; half covered Sept-Dec 2025 (~$75M
        in Q4), smaller different support in Q1 2026, then ends; CFO separately said 'high single digit'; CEO: QSR traffic from lower-income consumers "declining nearly double digits" in Q3 2025.
  [HS]  Harry Sonneborn, McDonald's first president (1959-1967), proposed owning the land under restaurants and
        leasing it to franchisees (Ray Kroc, "Grinding It Out", 1977; Chicago Tribune obituary, Oct 6, 1992, via
        Wikipedia: appointed first president and CEO in 1959). The line "We are not technically in the food business. We are in the real estate business" is
        widely attributed to him in later retellings; we found no primary record, so the video labels it as such.
Left out: average franchisee profit, total investment to open (secondary sources disagree), exact US rent rate
(10-K does not split US rent from royalties; the example's 10% is derived and labelled as an estimate).
"""
import json, os
from collections import Counter

M = 1e6
# ---- [K25] 2025
REV = dict(franchised=16_548, company=9_690, other=647, total=26_885)
FEES = dict(rent=10_442, royalty=6_018, initial=88)
FR_SALES, CONV_SALES = 129_675, 93_761
US_FR_REV, US_FR_SALES, US_RESTAURANTS, US_FR_SHARE = 7_371, 51_946, 13_706, 0.95
FR_OCC, FR_MARGIN = 2_618, 13_930
CO_COSTS = dict(food=3_006, payroll=2_905, occupancy=2_358)
CO_MARGIN, TOTAL_MARGIN = 1_422, 15_351
US_CO_MARGIN = {2024: 417, 2025: 360}
UNITS = dict(conventional=22_570, developmental=9_675, affiliate=11_072, company=2_039)
UNITS_TOTAL = 45_356
EMPLOYEES, FR_WORKERS = 150_000, 2_000_000                # "over" both
LAND_OWNED, BLDG_OWNED = 0.56, 0.80
PPE = dict(land=8_169, bldg_owned_land=22_202, bldg_leased_land=15_506, equipment=2_954, other=459)
PPE_COST, PPE_NET, ASSETS = 49_290, 28_241, 59_515
MIN_RENT_2026, MIN_RENT_2027, MIN_RENT_TOTAL = 3_045, 2_943, 31_451
TERM_YEARS = 20
LT_DEBT, INTEREST = 39_973, 1_582
# ---- history [K20] [K22] [K25]
RENTS = {2019: 7_500.2, 2020: 6_844.7, 2021: 8_381.1, 2022: 9_045.7, 2023: 9_840, 2024: 10_017, 2025: 10_442}
CO_SALES = {2019: 9_421, 2020: 8_139, 2021: 9_787, 2022: 8_748, 2023: 9_742, 2024: 9_782, 2025: 9_690}
FR_REV = {2019: 11_656, 2020: 10_726}
FR_M = {2019: 9_455, 2020: 8_519}
CO_M = {2019: 1_660, 2020: 1_158}
CO_UNITS_2019 = 2_636                                   # [K20] Company-operated restaurants, end of 2019
# ---- franchise terms [RD] [FDD] [Q325]
ROYALTY_OLD, ROYALTY_NEW = 0.04, 0.05
AD_MIN = 0.04
INITIAL_FEE = 45_000
EVM_DISCOUNT, EVM_COMPANY_SHARE = 0.15, 0.5

# ---- derived (every spoken number asserted)
systemwide = FR_SALES + REV["company"]
rev_per_dollar = REV["total"] / systemwide
fr_share_rev = REV["franchised"] / REV["total"]
co_share_rev = REV["company"] / REV["total"]
rent_share_fees = FEES["rent"] / REV["franchised"]
rent_share_total = FEES["rent"] / REV["total"]
co_margin_pct = CO_MARGIN / REV["company"]
fr_margin_pct = FR_MARGIN / REV["franchised"]
fr_share_margin = FR_MARGIN / TOTAL_MARGIN
franchised_units = UNITS_TOTAL - UNITS["company"]
us_fee_rate = US_FR_REV / US_FR_SALES
us_avg_sales = US_FR_SALES * M / (US_RESTAURANTS * US_FR_SHARE)
conv_rent_rate = FEES["rent"] / CONV_SALES
ppe_share_assets = PPE_NET / ASSETS
co_sales_2020 = CO_SALES[2020] / CO_SALES[2019] - 1
rent_2020 = RENTS[2020] / RENTS[2019] - 1
fr_rev_2020 = FR_REV[2020] / FR_REV[2019] - 1
fr_m_2020 = FR_M[2020] / FR_M[2019] - 1
co_m_2020 = CO_M[2020] / CO_M[2019] - 1
fr_occ_2019, fr_occ_2020 = FR_REV[2019] - FR_M[2019], FR_REV[2020] - FR_M[2020]
us_co_m_change = US_CO_MARGIN[2025] / US_CO_MARGIN[2024] - 1

# worked example (illustrative): a US franchised restaurant with $4M of yearly sales
EX_SALES = 4_000_000
EX_RENT_RATE = 0.10                     # estimate: US fees ~14.2% of sales minus a 4% royalty
ex_royalty = EX_SALES * ROYALTY_OLD
ex_rent = EX_SALES * EX_RENT_RATE
ex_ads = EX_SALES * AD_MIN
ex_to_mcd = ex_royalty + ex_rent
ex_left = EX_SALES - ex_royalty - ex_rent - ex_ads
ex_month, ex_day = ex_to_mcd / 12, ex_to_mcd / 365
ex_stack = ROYALTY_OLD + EX_RENT_RATE + AD_MIN

assert sum(FEES.values()) == REV["franchised"]                                   # 10,442 + 6,018 + 88
assert REV["franchised"] + REV["company"] + REV["other"] == REV["total"]           # 26,885
assert REV["franchised"] - FR_OCC == FR_MARGIN                                    # 13,930
assert abs(REV["company"] - sum(CO_COSTS.values()) - CO_MARGIN) <= 2               # 1,421 vs 1,422 (rounding)
assert abs(FR_MARGIN + CO_MARGIN - TOTAL_MARGIN) <= 1
assert sum(UNITS.values()) == UNITS_TOTAL                                         # 45,356
assert sum(PPE.values()) == PPE_COST                                              # 49,290
assert 10.4e3 < FEES["rent"] < 10.45e3          # "ten point four billion dollars in rent"
assert FEES["rent"] > FEES["royalty"]           # "more than it made in royalties"
assert 0.95 <= franchised_units / UNITS_TOTAL < 0.96   # "about ninety-five percent"
assert 2_000 < UNITS["company"] < 2_050         # "only about two thousand"
assert 139e3 < systemwide < 139.5e3             # "about a hundred and thirty-nine billion"
assert 0.19 < rev_per_dollar < 0.195            # "about nineteen cents"
assert 0.61 < fr_share_rev < 0.62 and 0.355 < co_share_rev < 0.365   # "about 62%", "about 36%"
assert 0.625 < rent_share_fees < 0.635          # "about sixty-three percent"
assert 0.385 < rent_share_total < 0.39          # "nearly four in ten"
assert 0.145 < co_margin_pct < 0.15             # "about fifteen cents on the dollar" (14.7%)
assert 0.84 < fr_margin_pct < 0.845             # "about eighty-four percent"
assert 0.90 < fr_share_margin < 0.91 and 0.09 < 1 - fr_share_margin < 0.10   # "about ninety" / "about nine"
assert 0.14 < us_fee_rate < 0.143               # "about fourteen point two percent"
assert 3.95e6 < us_avg_sales < 4.03e6           # "close to the average" for the $4M example
assert 0.11 < conv_rent_rate < 0.112            # cross-check: rent ~11% of conventional franchisees' sales
assert abs((us_fee_rate - ROYALTY_OLD) - EX_RENT_RATE) < 0.005   # "about ten percent"
assert 0.47 < ppe_share_assets < 0.48           # "nearly half"
assert ex_royalty == 160_000 and ex_rent == 400_000 and ex_ads == 160_000
assert ex_to_mcd == 560_000 and ex_left == 3_280_000
assert 46_600 < ex_month < 46_700               # "about forty-seven thousand a month"
assert 1_530 < ex_day < 1_540                   # "roughly fifteen hundred dollars every day"
assert abs(ex_to_mcd / EX_SALES - us_fee_rate) < 0.005   # example ~ matches the US average fee rate
assert abs(ex_stack - 0.18) < 1e-9              # "eighteen percent of sales"
assert -0.14 < co_sales_2020 < -0.13            # "about fourteen percent"
assert -0.09 < rent_2020 < -0.085               # "about nine percent"
assert -0.081 < fr_rev_2020 < -0.079            # "about eight percent"
assert -0.31 < co_m_2020 < -0.30                # "thirty percent"
assert -0.10 < fr_m_2020 < -0.098               # "about ten percent"
assert abs(fr_occ_2020 - fr_occ_2019) < 10      # franchised occupancy costs barely moved (2,201 -> 2,207)
years = list(RENTS)
assert all(RENTS[a] < RENTS[b] for a, b in zip(years[1:], years[2:]))   # "rose every year since"
assert 0 < CO_SALES[2025] / CO_SALES[2019] - 1 < 0.035   # "barely above twenty nineteen" (+2.9%)
assert UNITS["company"] < CO_UNITS_2019 * 0.8      # "though it now runs fewer of them" (2,636 -> 2,039, -23%)
assert all(2.9e3 < x < 3.1e3 for x in (MIN_RENT_2026, MIN_RENT_2027))   # "about three billion dollars of rent a year"
assert 3.0e3 < MIN_RENT_2026 < 3.05e3 and 31.4e3 < MIN_RENT_TOTAL < 31.5e3
assert -0.14 < us_co_m_change < -0.13           # "fell fourteen percent"
assert 39.9e3 < LT_DEBT < 40e3 and 1.55e3 < INTEREST < 1.6e3   # "about forty billion", "one point six billion"
print(f"systemwide ${systemwide/1e3:.1f}B · rev/$ {rev_per_dollar:.1%} · franchised {fr_share_rev:.1%} · co "
      f"{co_share_rev:.1%} · rent/fees {rent_share_fees:.1%} · rent/total {rent_share_total:.1%} · margins co "
      f"{co_margin_pct:.1%} fr {fr_margin_pct:.1%} · fr share of margin {fr_share_margin:.1%} · US fee rate "
      f"{us_fee_rate:.2%} · US avg ${us_avg_sales/1e6:.2f}M · conv rent {conv_rent_rate:.1%} · PPE/assets "
      f"{ppe_share_assets:.1%} · 2020: co sales {co_sales_2020:.1%} rent {rent_2020:.1%} fr rev {fr_rev_2020:.1%} "
      f"co m {co_m_2020:.1%} fr m {fr_m_2020:.1%} · ex ${ex_to_mcd:,.0f}/yr ${ex_month:,.0f}/mo ${ex_day:,.0f}/day")

S = []
def scene(say, **visual):
    S.append({"say": say, "visual": visual})

PH = "assets/photos/"
# ---------------------------------------------------------------- Hook (payoff in the first 10 s, promise, tease;
# the tease pays off in chapter 4)
scene("Last year, McDonald's collected over ten billion dollars in rent. That's more than it made from royalties on all the burgers its franchisees sold.",
      type="count", to=FEES["rent"] / 1e3, dp=1, prefix="$", suffix="B", label="rent McDonald's collected in 2025",
      sub=f"vs ${FEES['royalty'] / 1e3:.1f}B in royalties · McDonald's 10-K", color="gold")
scene("So is McDonald's really a burger company, or a landlord that happens to sell burgers? Using its latest annual report, we'll follow the money: who runs the restaurants, where every dollar of revenue comes from, and who owns the land underneath.",
      type="photo", layout="side", file=PH + "mcdonalds_arches_hill.jpg", focus=[0.5, 0.4],
      value="Burgers or rent?", label="McDonald's, by its own numbers", sub="2025 annual report (10-K)", color="gold")
scene("And by the end, you'll see an example restaurant's payments to McDonald's, worked out line by line. It comes to roughly fifteen hundred dollars, every single day.",
      type="stat", value=f"${ex_day:,.0f}", label="a day, from one example restaurant",
      sub="illustrative · worked out in chapter four", color="green")

# ---------------------------------------------------------------- 1
scene("Chapter one. Who runs the restaurants.", type="chapter", n=1, title="Who runs the restaurants")
scene("At the end of twenty twenty-five, there were forty-five thousand, three hundred and fifty-six McDonald's restaurants worldwide. About ninety-five percent were franchised. McDonald's itself ran only about two thousand.",
      type="stat_grid", title="McDonald's restaurants, end of 2025",
      items=[{"value": f"{UNITS_TOTAL:,}", "label": "restaurants", "sub": "worldwide", "color": "gold"},
             {"value": "95%", "label": "franchised", "sub": f"{franchised_units:,} restaurants", "color": "green"},
             {"value": f"{UNITS['company']:,}", "label": "run by McDonald's", "sub": "company-operated", "color": "blue"}])
scene("So the person handing you your fries usually doesn't work for McDonald's. Its annual report counts over two million people in franchised restaurants, versus about a hundred and fifty thousand McDonald's employees, offices included.",
      type="photo", layout="side", file=PH + "mcdonalds_drive_thru.jpg", focus=[0.5, 0.5],
      value="2 million+", label="people work in franchised restaurants",
      sub="vs ~150,000 McDonald's employees, offices included", color="green")
scene("Franchises come in three types. Conventional franchisees, about twenty-two and a half thousand restaurants, rent their site from McDonald's. Developmental licensees, and affiliates, which are mostly in China and Japan, put up their own property and mainly pay a royalty.",
      type="hbars", title="McDonald's restaurants by type, end of 2025",
      items=[{"label": "Conventional franchise", "value": UNITS["conventional"], "display": f"{UNITS['conventional']:,} · rent + royalty", "color": "green"},
             {"label": "Affiliates", "value": UNITS["affiliate"], "display": f"{UNITS['affiliate']:,} · royalty", "color": "gold"},
             {"label": "Developmental license", "value": UNITS["developmental"], "display": f"{UNITS['developmental']:,} · royalty", "color": "gold"},
             {"label": "Run by McDonald's", "value": UNITS["company"], "display": f"{UNITS['company']:,}", "color": "blue"}])
scene("That's why you'll see the same arches in Tokyo, often run by a local partner rather than by McDonald's itself.",
      type="photo", layout="side", file=PH + "mcdonalds_tokyo.jpg", focus=[0.5, 0.4],
      value="Same arches", label="different owners", sub="affiliates: mostly China and Japan · McDonald's 10-K", color="gold")
scene("Here's the first surprise. Customers spent about a hundred and thirty-nine billion dollars at McDonald's restaurants last year. But McDonald's own revenue was just under twenty-seven billion. About nineteen cents of every dollar. So where does that twenty-seven billion come from?",
      type="equation", title="Who keeps the money? (2025)",
      lines=[{"text": f"${systemwide / 1e3:.1f}B spent at McDonald's restaurants", "color": "muted", "size": 72},
             {"text": f"→ ${REV['total'] / 1e3:.1f}B McDonald's revenue", "color": "gold", "size": 100},
             {"text": f"≈ {rev_per_dollar * 100:.0f}¢ of each dollar", "color": "green", "size": 80}])

# ---------------------------------------------------------------- 2
scene("Chapter two. Where the money comes from.", type="chapter", n=2, title="Where the money comes from")
scene("Three places. Fees from franchisees: sixteen and a half billion dollars, about sixty-two percent. Sales at the restaurants McDonald's runs itself: nine point seven billion, about thirty-six percent. And a small slice of other revenue, mostly technology fees and brand licensing.",
      type="donut", title=f"McDonald's revenue, 2025 (${REV['total'] / 1e3:.1f}B)",
      segments=[{"label": "Franchise fees $16.5B", "value": REV["franchised"], "color": "green"},
                {"label": "Own restaurants $9.7B", "value": REV["company"], "color": "blue"},
                {"label": "Other $0.6B", "value": REV["other"], "color": "slate"}],
      center=f"{fr_share_rev:.0%}", center_sub="from franchisees")
scene("Now split those franchise fees. Rent: ten point four billion dollars. Royalties, a percentage of every sale: six billion. And initial fees, paid when a restaurant opens or a franchise is granted: just eighty-eight million.",
      type="columns", title="What franchisees paid McDonald's, 2025", highlight=0,
      items=[{"label": "Rent", "value": FEES["rent"], "display": "$10.4B", "color": "gold"},
             {"label": "Royalties", "value": FEES["royalty"], "display": "$6.0B", "color": "green"},
             {"label": "Initial fees", "value": FEES["initial"], "display": "$88M", "color": "blue"}],
      note="Source: McDonald's 10-K, 2025 (Franchise Arrangements)")
scene("So rent alone is about sixty-three percent of what franchisees pay. And nearly four in ten dollars of McDonald's total revenue.",
      type="share", title="How big is rent?",
      rows=[{"label": "Share of franchise fees", "share": rent_share_fees, "color": "gold", "dp": 0},
            {"label": "Share of all McDonald's revenue", "share": rent_share_total, "color": "green", "dp": 0}],
      note="Rent $10.4B · fees $16.5B · revenue $26.9B · McDonald's 10-K")
scene("But revenue isn't profit. Take the restaurants McDonald's runs. Nine point seven billion in sales. Minus about three billion for food and paper. Minus two point nine billion for staff. Minus two point four billion for occupancy and other costs. What's left: one point four billion dollars.",
      type="waterfall", title="McDonald's-run restaurants, 2025",
      steps=[{"label": "Sales", "value": REV["company"] * M, "kind": "start", "display": "$9.69B"},
             {"label": "Food & paper", "value": CO_COSTS["food"] * M, "kind": "minus", "display": "−$3.01B"},
             {"label": "Staff", "value": CO_COSTS["payroll"] * M, "kind": "minus", "display": "−$2.91B"},
             {"label": "Occupancy, other", "value": CO_COSTS["occupancy"] * M, "kind": "minus", "display": "−$2.36B"},
             {"label": "Margin", "value": CO_MARGIN * M, "kind": "total", "display": "$1.42B"}])
scene("That's about fifteen cents on the dollar. That's the burger business: busy, real, and thin. A price war, a jump in wages, or pricier beef lands right here.",
      type="photo", layout="side", file=PH + "mcdonalds_big_mac.jpg", focus=[0.5, 0.5],
      value=f"{co_margin_pct:.1%}", label="margin at McDonald's-run restaurants",
      sub="2025 · sales minus food, staff, occupancy", color="blue")
scene("Now the franchise side. Sixteen and a half billion dollars in fees. The main cost is the property itself: two point six billion of leases and depreciation. What's left is thirteen point nine billion. A margin of about eighty-four percent.",
      type="versus", title="Restaurant margin, 2025",
      left={"label": "Run by McDonald's", "value": f"{co_margin_pct:.0%}", "sub": "$1.42B on $9.69B", "color": "blue"},
      right={"label": "Franchised", "value": f"{fr_margin_pct:.0%}", "sub": "$13.93B on $16.55B", "color": "green"},
      verdict="Same arches. Very different math.")
scene("So franchisees bring in about sixty-two percent of revenue, but about ninety percent of restaurant margin, the annual report says. Which raises the real question. What exactly are they paying rent for?",
      type="stat", value="~90%", label="of McDonald's restaurant margin came from franchisees",
      sub=f"but {fr_share_rev:.0%} of revenue · McDonald's 10-K, 2025", color="green")

# ---------------------------------------------------------------- 3
scene("Chapter three. The landlord under the arches.", type="chapter", n=3, title="The landlord under the arches")
scene("Look at a typical McDonald's. The building, the parking lot, the corner it sits on. For most conventional franchises, McDonald's owns that site, or holds a long lease on it, and rents it to the franchisee.",
      type="photo", layout="full", file=PH + "mcdonalds_restaurant_lot.jpg", focus=[0.55, 0.5],
      value="The site", label="McDonald's owns or leases it · the franchisee rents it", color="gold")
scene("The idea goes back to the company's early years, and Harry Sonneborn, who became McDonald's first president. He's widely quoted as saying: we are not technically in the food business, we are in the real estate business. We couldn't find an original record of those exact words, so treat it as a reported quote.",
      type="quote", text="\"We are not technically in\nthe food business. We are in\nthe real estate business.\"",
      first_color="text", color="gold", source="Harry Sonneborn, as widely quoted · no primary record found")
scene("The filings back up the idea, if not the quote. McDonald's owns about fifty-six percent of the land, and about eighty percent of the buildings, for restaurants in the markets it manages directly. Where it leases the land, the lease usually runs around twenty years.",
      type="stat_grid", title="Who owns the site? (McDonald's 10-K, 2025)",
      items=[{"value": "56%", "label": "of the land", "sub": "owned by McDonald's", "color": "gold"},
             {"value": "80%", "label": "of the buildings", "sub": "owned by McDonald's", "color": "green"},
             {"value": f"~{TERM_YEARS} yrs", "label": "typical lease", "sub": "where it rents the land", "color": "blue"}])
scene("On the balance sheet, that's a property empire. At original cost: eight point two billion dollars of land, twenty-two billion of buildings on land it owns, and fifteen and a half billion of buildings on land it leases.",
      type="hbars", title="McDonald's property & equipment, at cost (end of 2025)",
      items=[{"label": "Buildings, owned land", "value": PPE["bldg_owned_land"], "display": "$22.2B", "color": "green"},
             {"label": "Buildings, leased land", "value": PPE["bldg_leased_land"], "display": "$15.5B", "color": "green"},
             {"label": "Land", "value": PPE["land"], "display": "$8.2B", "color": "gold"},
             {"label": "Equipment etc.", "value": PPE["equipment"], "display": "$3.0B", "color": "slate"}])
scene("After depreciation, property and equipment is on the books at twenty-eight point two billion dollars. That's nearly half of all McDonald's assets.",
      type="equation", title="How much is property?",
      lines=[{"text": f"${PPE_NET / 1e3:.1f}B property & equipment (net)", "color": "muted", "size": 76},
             {"text": f"÷ ${ASSETS / 1e3:.1f}B total assets", "color": "text", "size": 76},
             {"text": f"= {ppe_share_assets:.0%} of total assets (book value)", "color": "gold", "size": 90}])
scene("And here's the clever part. A franchise usually lasts twenty years. When it ends, McDonald's still controls the land and the building. It can sign a new deal with the same owner, pick a different one, or close the restaurant. So what does a franchisee actually pay, year after year?",
      type="timeline", title="A typical conventional franchise",
      events=[{"when": "Year 0", "text": "Initial fee,\nfranchise starts"},
              {"when": "Years 1–20", "text": "Rent + royalty\non every sale"},
              {"when": "Year 20", "text": "Term ends"},
              {"when": "After", "text": "McDonald's still\ncontrols the site"}])

# ---------------------------------------------------------------- 4
scene("Chapter four. One restaurant's checks.", type="chapter", n=4, title="One restaurant's checks")
scene("Let's build an example. It's illustrative, not one real restaurant. Picture a US McDonald's selling four million dollars of food a year. That's close to the average for a franchised US restaurant, based on the annual report.",
      type="photo", layout="side", file=PH + "mcdonalds_big_mac_meal.jpg", focus=[0.5, 0.5],
      title="Example restaurant (illustrative)", value="$4M", label="of sales a year",
      sub=f"US franchised average ≈ ${us_avg_sales / 1e6:.1f}M · from McDonald's 10-K", color="gold")
scene("Typical terms, from summaries of McDonald's franchise disclosure document: a royalty of four percent of sales for most existing US restaurants, and five percent for new ones since twenty twenty-four. At least four percent for advertising. Rent, also a share of sales, that varies a lot by site. And a forty-five thousand dollar fee at the start.",
      type="table", title="What a US franchisee pays",
      header=["Fee", "How much", "Goes to"],
      rows=[["Royalty", "4% of sales (5% if new)", "McDonald's"], ["Rent", "% of sales, varies by site", "McDonald's"],
            ["Advertising", "at least 4% of sales", "marketing"], ["Initial fee", "$45,000, once", "McDonald's"]],
      col_colors={"1": "gold", "2": "muted"})
scene("How much rent is typical? In the US, the rent, royalties and fees franchisees paid McDonald's came to about fourteen point two percent of their sales. Take out a four percent royalty, and rent is roughly ten percent. That's our estimate, not a quoted rate.",
      type="equation", title="Estimating rent (US, 2025)",
      lines=[{"text": "$7.37B fees ÷ $51.9B franchisee sales", "color": "muted", "size": 72},
             {"text": f"= {us_fee_rate:.1%} of sales", "color": "text", "size": 100},
             {"text": f"− 4% royalty ≈ {EX_RENT_RATE:.0%} rent (estimate)", "color": "gold", "size": 80}])
scene("So, for our four million dollar restaurant. A four percent royalty: a hundred and sixty thousand dollars. About ten percent rent: four hundred thousand. Four percent for advertising: another hundred and sixty thousand, which funds marketing rather than McDonald's revenue. That leaves about three point two eight million for everything else.",
      type="waterfall", title="Example: $4M of sales a year (illustrative)",
      steps=[{"label": "Sales", "value": EX_SALES, "kind": "start", "display": "$4.00M"},
             {"label": "Royalty 4%", "value": ex_royalty, "kind": "minus", "display": "−$160K"},
             {"label": "Rent ~10%", "value": ex_rent, "kind": "minus", "display": "−$400K"},
             {"label": "Ads 4%", "value": ex_ads, "kind": "minus", "display": "−$160K"},
             {"label": "Left", "value": ex_left, "kind": "total", "display": "$3.28M"}])
scene("Add up McDonald's part. Royalty plus rent is about five hundred and sixty thousand dollars a year. That's about forty-seven thousand a month, or roughly fifteen hundred dollars every day.",
      type="stat_grid", title="Paid to McDonald's (example)",
      items=[{"value": "$560K", "label": "a year", "sub": "royalty + rent", "color": "gold"},
             {"value": f"${ex_month / 1e3:.1f}K", "label": "a month", "sub": "every month", "color": "green"},
             {"value": f"${ex_day:,.0f}", "label": "a day", "sub": "open or slow", "color": "blue"}])
scene("Out of what's left, the franchisee pays for food, crew, utilities and equipment. Under the typical deal, also the site's property taxes, insurance and upkeep. Plus any loans taken to buy in. Notice what McDonald's is paid on: sales, not profit. If costs rise, its cut doesn't shrink. So what happens when sales themselves fall?",
      type="bullets", title="Paid from the franchisee's $3.28M",
      items=["Food and paper", "Crew wages", "Property taxes, insurance, upkeep", "Loan payments", "Whatever is left: profit"])

# ---------------------------------------------------------------- 5
scene("Chapter five. Why rent is steadier.", type="chapter", n=5, title="Why rent is steadier")
scene("Twenty twenty was the test. Lockdowns shut dining rooms around the world. Sales at McDonald's-run restaurants fell about fourteen percent. Rent from franchisees fell about nine percent. Total franchise fees, about eight percent.",
      type="hbars", title="2020 vs 2019: how far each fell",
      items=[{"label": "Sales, McDonald's-run", "value": -co_sales_2020, "display": f"−{-co_sales_2020:.0%}", "color": "red"},
             {"label": "Rent from franchisees", "value": -rent_2020, "display": f"−{-rent_2020:.0%}", "color": "gold"},
             {"label": "All franchise fees", "value": -fr_rev_2020, "display": f"−{-fr_rev_2020:.0%}", "color": "green"}])
scene("Profit shows it even more. Margins at McDonald's-run restaurants fell thirty percent. Franchised margins fell only about ten percent: the landlord's costs are small, mostly leases and depreciation, with no food or wages to pay.",
      type="versus", title="Restaurant margins, 2020 vs 2019",
      left={"label": "Run by McDonald's", "value": f"−{-co_m_2020:.0%}", "sub": "$1.66B → $1.16B", "color": "red"},
      right={"label": "Franchised", "value": f"−{-fr_m_2020:.0%}", "sub": "$9.46B → $8.52B", "color": "green"},
      verdict="Thin margins fall hardest.")
scene("And since twenty twenty, rent has climbed every single year, to ten point four billion dollars. Sales at McDonald's own restaurants? Barely above twenty nineteen, though it now runs fewer of them.",
      type="columns", title="Rent McDonald's collected from franchisees", highlight=1,
      items=[{"label": str(y), "value": RENTS[y] * M, "display": f"${RENTS[y] / 1e3:.1f}B",
              "color": "red" if y == 2020 else ("gold" if y == 2025 else "green")} for y in years],
      note=f"Own-restaurant sales: ${CO_SALES[2019] / 1e3:.1f}B (2019, {CO_UNITS_2019:,} restaurants) → ${CO_SALES[2025] / 1e3:.1f}B (2025, {UNITS['company']:,}) · McDonald's 10-Ks")
scene("There's also a floor. Conventional franchise deals include a minimum rent. Under existing agreements, franchisees owe McDonald's at least three billion dollars of rent in twenty twenty-six, and about thirty-one and a half billion over the life of those agreements.",
      type="stat", value=f"${MIN_RENT_TOTAL / 1e3:.1f}B", label="minimum rent owed under current franchise deals",
      sub=f"${MIN_RENT_2026 / 1e3:.1f}B of it due in 2026 · McDonald's 10-K", color="gold")
scene("That's the machine. Franchisees invest and run the restaurants. Sales grow, so rent and royalties grow. McDonald's puts part of that money into new sites and remodels. And more sites mean more rent. But a landlord is only as strong as its tenants.",
      type="flywheel", title="The McDonald's machine", center="RENT",
      steps=["Franchisees run it", "Sales grow", "Rent & royalties grow", "New sites"])

# ---------------------------------------------------------------- 6
scene("Chapter six. The risks.", type="chapter", n=6, title="The risks")
scene("McDonald's says so itself. Its annual report warns that its success relies to a large degree on the financial success and cooperation of its franchisees.",
      type="quote", text="\"...relies to a large degree on\nthe financial success and\ncooperation of our franchisees.\"",
      first_color="text", color="text", source="McDonald's 10-K, 2025 · risk factors")
scene("That cooperation gets tested on price. In twenty twenty-four, as McDonald's prepared a five-dollar meal deal, CNBC reported that a franchisee group warned it couldn't last without company money. In September twenty twenty-five, Extra Value Meals returned, at least fifteen percent off. McDonald's said it would cover half of that discount for the rest of the year, with smaller support ending in early twenty twenty-six.",
      type="timeline", title="The value-menu fights",
      events=[{"when": "Jan 2024", "text": "New-restaurant\nroyalty 4% → 5%"},
              {"when": "Jun 2024", "text": "$5 Meal Deal"},
              {"when": "Sep 2025", "text": "Extra Value\nMeals, 15%+ off"},
              {"when": "Q1 2026", "text": "Company's share\nof discount ends"}])
scene("Why the tension? McDonald's is paid on sales. Franchisees live on profit. A discount that brings in more customers can lift sales, and McDonald's rent and royalties, while squeezing the owner's margin. And in late twenty twenty-five, McDonald's boss said fast-food visits from lower-income customers were falling nearly double digits.",
      type="photo", layout="side", file=PH + "mcdonalds_menu_boards.jpg", focus=[0.5, 0.5],
      value="Sales ≠ profit", label="McDonald's is paid on sales · owners live on profit",
      sub="lower-income QSR visits: down nearly double digits (Q3 2025, per McDonald's CEO)", color="red")
scene("There are other pressure points too. McDonald's own US restaurants saw their margins fall fourteen percent in twenty twenty-five, as sales slipped and costs rose. New restaurants now pay a five percent royalty, up from four. And McDonald's carries about forty billion dollars of long-term debt, with about one point six billion of interest last year. So what can you take from all this?",
      type="bullets", title="Other risks in the numbers", color="red",
      items=["US company-run margins −14% (2025)", "New royalty 5%, up from 4%", "$40B long-term debt", "$1.6B interest in 2025"])

# ---------------------------------------------------------------- 7
scene("Chapter seven. Three lessons.", type="chapter", n=7, title="Three lessons")
scene("Lesson one: judge income by what you keep, not what comes in. McDonald's own restaurants brought in thirty-six percent of revenue, but only about nine percent of restaurant profit. Before you chase a bigger side hustle, check its margin.",
      type="versus", title="Lesson 1: Look at what you keep",
      left={"label": "Run by McDonald's", "value": f"{1 - fr_share_margin:.0%}", "sub": f"of profit · {co_share_rev:.0%} of revenue", "color": "blue"},
      right={"label": "Franchised", "value": f"{fr_share_margin:.0%}", "sub": f"of profit · {fr_share_rev:.0%} of revenue", "color": "green"},
      verdict="Margin beats revenue")
scene("Lesson two: build your fixed costs on your floor, not your best month. McDonald's knows about three billion dollars of rent a year is locked in. If your income swings, find your lowest month of the past year, and fit rent, bills and debt payments inside it.",
      type="equation", title="Lesson 2: Budget on your floor",
      lines=[{"text": "Lowest month last year: $3,000", "color": "muted", "size": 80},
             {"text": "Fixed costs ≤ $3,000", "color": "gold", "size": 110},
             {"text": "Better months → savings", "color": "green", "size": 80}])
scene("Lesson three: add up every percentage before you sign. In our example, royalty, rent and advertising took eighteen percent of sales before a single bun was bought. Franchises, delivery apps, payment fees, fund fees: small percentages stack. Add them all, then decide.",
      type="hbars", title="Lesson 3: Percentages stack (example)",
      items=[{"label": "Royalty", "value": ROYALTY_OLD, "display": "4%", "color": "green"},
             {"label": "Rent (estimate)", "value": EX_RENT_RATE, "display": "~10%", "color": "gold"},
             {"label": "Advertising", "value": AD_MIN, "display": "4%", "color": "blue"},
             {"label": "Total, before food or staff", "value": ex_stack, "display": f"{ex_stack:.0%} of sales", "color": "red"}])
scene("So, is McDonald's a burger company or a landlord? Honestly, both. The burgers make the sales, and the sales pay the rent. And the rent and royalties from franchisees are the steadiest money under the arches.",
      type="photo", layout="side", file=PH + "mcdonalds_arches_sign.jpg", focus=[0.45, 0.4],
      value="Both.", label="burgers make the sales", sub="and the sales pay the rent", color="gold")
scene("If you learned something, subscribe. We break down how money and business really work, every week.",
      type="cta", lines=["How money", "really works."], sub="Subscribe for weekly breakdowns")

# ---------------------------------------------------------------- checks
types = [s["visual"]["type"] for s in S]
for a, b in zip(S, S[1:]):
    assert a["visual"]["type"] != b["visual"]["type"], ("same visual twice in a row", a["say"][:40])
words = sum(len(s["say"].split()) for s in S)
chapters = [s["visual"]["title"] for s in S if s["visual"]["type"] == "chapter"]
assert 1400 <= words <= 1700, words
assert 40 <= len(S) <= 70, len(S)
assert 6 <= len(chapters) <= 7
assert len(set(types)) >= 10
assert 6 <= types.count("photo") <= 10, types.count("photo")
assert S[0]["say"].lower().startswith("last year, mcdonald's collected over ten billion dollars in rent")
intro_words = sum(len(x["say"].split()) for x in S[:next(i for i, x in enumerate(S) if x["visual"]["type"] == "chapter")])
assert intro_words <= 150, intro_words
LOOPS = ["So where does that twenty-seven billion come from?", "What exactly are they paying rent for?",
         "So what does a franchisee actually pay, year after year?", "So what happens when sales themselves fall?",
         "But a landlord is only as strong as its tenants.", "So what can you take from all this?"]
ch_idx = [i for i, x in enumerate(S) if x["visual"]["type"] == "chapter"]
for i, loop in zip(ch_idx[1:], LOOPS):
    assert S[i - 1]["say"].endswith(loop), (S[i - 1]["say"][-60:], loop)
for p in [s["visual"]["file"] for s in S if s["visual"]["type"] == "photo"]:
    assert os.path.exists(os.path.join(os.path.dirname(__file__), "..", "..", p)), p

SOURCES = [
    "McDonald's Form 10-K for 2025 (revenues, margins, restaurants, property, franchise terms, minimum rents, risks): https://www.sec.gov/Archives/edgar/data/63908/000006390826000035/mcd-20251231.htm",
    "McDonald's Form 10-K for 2022 (rents and own-restaurant sales 2020-2022): https://www.sec.gov/Archives/edgar/data/63908/000006390823000012/mcd-20221231.htm",
    "McDonald's Form 10-K for 2020 (2019 vs 2020): https://www.sec.gov/Archives/edgar/data/63908/000006390821000013/mcd-20201231.htm",
    "Restaurant Dive, McDonald's raises royalty rate on new restaurants (Sept 22, 2023): https://www.restaurantdive.com/news/mcdonalds-raises-royalty-rate-on-new-restaurants-by-25-percent/694463/",
    "Entrepreneur, McDonald's franchise listing (FDD summary: $45,000 initial fee, 4%+ advertising): https://www.entrepreneur.com/franchises/mcdonalds/282570",
    "CNBC, franchisee group says $5 value meal can't last without company investment (May 21, 2024): https://www.cnbc.com/2024/05/21/mcdonalds-franchisee-group-value-meal.html",
    "Fortune, McDonald's Extra Value Meals (Sept 2, 2025): https://fortune.com/2025/09/02/mcdonalds-slashes-prices-extra-value-meals-lower-income-consumer/",
    "McDonald's Q3 2025 earnings call transcript (Nov 5, 2025): https://www.fool.com/earnings/call-transcripts/2025/11/05/mcdonalds-mcd-q3-2025-earnings-call-transcript",
    "Ray Kroc, Grinding It Out (1977), and Harry J. Sonneborn biography: https://en.wikipedia.org/wiki/Harry_J._Sonneborn",
]

DESCRIPTION = (
    "How does McDonald's really make money? Its 2025 annual report shows McDonald's collected over $10 billion in "
    "rent from franchisees, more than it earned in royalties. We break down the McDonald's business model: who runs "
    "the restaurants (about 95% franchised), revenue from rent vs royalties vs its own restaurants, margins of 84% vs "
    "15%, the land and buildings it owns, one restaurant's payments worked out step by step, why rent is steadier "
    "than selling burgers, the value-menu fights with franchisees, and three money lessons.\n\n"
    "Notes: figures are from McDonald's 10-K filings unless stated. The $4 million restaurant is an illustrative "
    "example; the ~10% rent rate is our estimate (US franchise fees were 14.2% of US franchisee sales in 2025, minus "
    "a 4% royalty); real rent varies widely by site. Fee terms come from summaries of McDonald's Franchise "
    "Disclosure Document. The Sonneborn quote is widely attributed but we found no primary record of the exact "
    "wording. \"Margin\" = McDonald's restaurant margin as defined in its 10-K.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in SOURCES) + "\n\n"
    "For education only. Not financial or investment advice. Not affiliated with McDonald's.\n\n"
    "#mcdonalds #businessmodel #franchise #realestate #business"
)

spec = {
    "id": "L016_mcdonalds", "currency": "usd", "voice": "af_heart", "speed": 1.0, "gap": 0.35,
    "badge": "BUSINESS BREAKDOWN",
    "disclaimer": "Figures: McDonald's 10-K filings · example restaurant is illustrative · not investment advice",
    "title": "How McDonald's Really Makes Money",
    "intro_chapter": "$10B in rent",
    "thumbnail": {"big": f"${FEES['rent'] / 1e3:.1f}B", "line": "of rent in one year", "tag": "MCDONALD'S", "color": "gold",
                  "photo": {"file": PH + "mcdonalds_arches_sign.jpg", "focus": [0.45, 0.4]}},
    "description": DESCRIPTION,
    "tags": ["how mcdonalds makes money", "mcdonalds business model", "mcdonalds real estate", "mcdonalds franchise",
             "mcdonalds rent", "franchise royalty", "business breakdown", "how franchises work",
             "harry sonneborn", "mcdonalds value menu", "business model explained", "real estate business"],
    "localizations": {
        "es": {"title": "Cómo gana dinero McDonald's realmente",
               "summary": "McDonald's cobró más de 10.000 millones de dólares en alquiler a sus franquiciados en "
                          "2025, más que en regalías. Con su informe anual explicamos el modelo de negocio: el 95% "
                          "de restaurantes franquiciados, alquiler frente a regalías, márgenes del 84% frente al "
                          "15%, los terrenos que posee, los pagos de un restaurante de ejemplo, los riesgos y tres "
                          "lecciones de dinero."},
        "pt": {"title": "Como o McDonald's realmente ganha dinheiro",
               "summary": "O McDonald's recebeu mais de US$ 10 bilhões em aluguel dos franqueados em 2025, mais do "
                          "que em royalties. Com o relatório anual, explicamos o modelo de negócio: 95% de "
                          "restaurantes franqueados, aluguel vs royalties, margens de 84% vs 15%, os terrenos que "
                          "possui, os pagamentos de um restaurante de exemplo, os riscos e três lições de dinheiro."},
        "hi": {"title": "McDonald's असल में पैसे कैसे कमाता है",
               "summary": "2025 में McDonald's ने अपने फ्रैंचाइज़ी से 10 अरब डॉलर से ज़्यादा किराया वसूला, जो "
                          "रॉयल्टी से भी ज़्यादा है। सालाना रिपोर्ट से समझिए बिज़नेस मॉडल: 95% रेस्टोरेंट "
                          "फ्रैंचाइज़्ड, किराया बनाम रॉयल्टी, 84% बनाम 15% मार्जिन, ज़मीन और इमारतें, एक उदाहरण "
                          "रेस्टोरेंट का भुगतान, जोखिम और पैसों के तीन सबक।"},
        "id": {"title": "Cara McDonald's Sebenarnya Menghasilkan Uang",
               "summary": "Pada 2025 McDonald's menerima lebih dari 10 miliar dolar AS sewa dari pewaralabanya, "
                          "lebih besar dari royalti. Dari laporan tahunannya kita bedah model bisnisnya: 95% gerai "
                          "waralaba, sewa vs royalti, margin 84% vs 15%, tanah dan gedung yang dimiliki, pembayaran "
                          "satu gerai contoh, risikonya, dan tiga pelajaran keuangan."},
        "de": {"title": "Wie McDonald's wirklich Geld verdient",
               "summary": "McDonald's hat 2025 über 10 Milliarden Dollar Miete von seinen Franchisenehmern kassiert, "
                          "mehr als an Lizenzgebühren. Anhand des Geschäftsberichts zeigen wir das Geschäftsmodell: "
                          "95 % Franchise-Restaurants, Miete vs. Lizenzgebühren, Margen von 84 % vs. 15 %, Grundstücke "
                          "und Gebäude, die Zahlungen eines Beispiel-Restaurants, Risiken und drei Geld-Lektionen."},
        "fr": {"title": "Comment McDonald's gagne vraiment de l'argent",
               "summary": "En 2025, McDonald's a encaissé plus de 10 milliards de dollars de loyers auprès de ses "
                          "franchisés, plus que ses redevances. Avec son rapport annuel, on décortique le modèle : "
                          "95 % de restaurants franchisés, loyers contre redevances, marges de 84 % contre 15 %, "
                          "terrains et bâtiments, les paiements d'un restaurant type, les risques et trois leçons."},
    },
    "scenes": S,
}
assert len(spec["title"]) <= 60 and spec["title"].startswith("How McDonald's")
assert len(spec["thumbnail"]["big"]) <= 6 and len(spec["thumbnail"]["line"]) <= 22
assert all(len(l["title"]) <= 60 for l in spec["localizations"].values())
assert len(spec["description"].encode()) < 4500, len(spec["description"].encode())

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "L016_mcdonalds.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out, len(S), "scenes,", words, "words,", len(chapters), "chapters, intro", intro_words, "words, title",
      len(spec["title"]), "chars")
print("types:", dict(Counter(types)))
