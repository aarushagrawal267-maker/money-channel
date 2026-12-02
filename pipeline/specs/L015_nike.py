"""Long-form L015 (founder story / case study): Phil Knight and Nike, from a car trunk to $46 billion.

Sources (checked 2026-12-02). Nike's fiscal year ends May 31. Dollar figures in $, not inflation-adjusted.
  [K26] Nike Form 10-K for fiscal 2026 (filed Jul 15, 2026; year ended May 31, 2026): revenues FY24/25/26
        $51,362M / $46,309M / $46,398M; net income $5,700M / $3,219M / $3,108M; NIKE Brand revenues FY26
        $45,222M (wholesale $27,453M, NIKE Direct $17,720M); FY25 wholesale $25,883M, NIKE Direct $18,783M;
        Jordan Brand sales (inside NIKE Brand) FY26 $7,034M; inventories $7,501M, accounts receivable $5,931M
        (May 31, 2026); ~73,000 employees; strategy: "Repositioning NIKE Brand Digital as a full-price platform
        and reinvesting in wholesale distribution"; Class A holders elect three-quarters of the board; Swoosh,
        LLC (formed by Philip Knight, "our Chairman Emeritus") owns ~79% of Class A stock (Jun 30, 2026);
        Elliott Hill CEO since 2024; "incorporated in 1967".
  [K24] Nike Form 10-K for fiscal 2024: NIKE Direct $21,519M, NIKE Brand revenues $49,322M.
  [K17] Nike Form 10-K for fiscal 2017: direct-to-consumer sales $9,082M, NIKE Brand revenues $32,233M;
        "In June 2017, we announced the Consumer Direct Offense".
  [NHS] Nike, "The Handshake That Started It All" (about.nike.com): Knight and Bowerman shook hands Jan 25, 1964
        at lunch in Portland -> Blue Ribbon Sports; Bowerman was Knight's University of Oregon track coach;
        Knight's Stanford paper: "Can Japanese sports shoes do to German sports shoes what Japanese cameras did
        to German cameras?"
  [NSW] Nike, "The Nike Swoosh logo" (about.nike.com): Carolyn Davidson, Portland State design student (Knight
        taught accounting there), invoiced $35 in 1971; Knight: "Well, I don't love it, but it will grow on me";
        first Swoosh shoe: "the Nike" football (soccer) boot, made in Mexico, $16.95.
  [NMS] Nike, "From Waffle Iron to World Stage: The True Story of the Nike Moon Shoe" (about.nike.com): Bowerman's
        waffle-iron experiment in 1971 (liquid urethane, iron glued shut, a wedding present ruined); Moon Shoe
        prototypes for the 1972 U.S. Olympic Trials in Eugene; Waffle Trainer 1975 ("first blockbuster").
  [PAT] US Patent 3,793,750, W. J. Bowerman, "Athletic shoe for artificial turf" (studded sole), filed Aug 30,
        1972, granted Feb 26, 1974, application by BRS Inc.
  [IDCH] International Directory of Company Histories, "NIKE, Inc." (Gale, via Encyclopedia.com): Knight set
        up BRS for his Japanese partner; Bowerman put in $500 to equal Knight's investment (1964); 1964: 1,300
        pairs, $8,000; 1965: $20,000; Nissho Iwai financing from 1971; first year of own products $1.96M (1972);
        1974 ~$5M; 1976 $14M; Dec 1980 IPO, two million shares (exact date Dec 2, 1980 per [FOOL]); fiscal 1984 profit down almost 30%; $2.2M loss in
        the quarter to Nov 1984; ~400 layoffs in 1984.
  [AP81] Associated Press, "Nike's empire grows by leaps and bounds" (Oregon Daily Emerald, Oct 2, 1981): sales
        $28.7M (1977) -> $457.7M (fiscal 1981); net income $1.5M -> $25.9M; overtook Adidas as top U.S. athletic
        shoe seller "last year" (1980).
  [KGW] KGW (Portland), "Ten business lessons from the lawsuit that gave birth to Nike": Onitsuka's rep offered to
        buy 51% (1971; Shoji Kitami, per Knight's deposition and the case file); Knight sued in 1973; 10-day trial Apr 1974; judge sided with Knight; ~$400,000 settlement.
  [SD]  Phil Knight, "Shoe Dog" (Scribner, 2016), and the publisher's description (via Stanford GSB): sold shoes
        from the trunk of his Plymouth Valiant; borrowed heavily as sales doubled; in 1975 the bank dropped the
        company and Nissho Iwai paid off the bank debt. MEMOIR-ONLY claims are labelled as Knight's account.
  [CPX] Complex, "The true story behind the 'banned' Air Jordan" (2017): the shoe the NBA objected to in 1984 was
        most likely the Nike Air Ship. Jordan signed Oct 1984 and the Air Jordan 1 went on sale Apr 1985 (sneaker
        press, e.g. Sneaker News; IDCH says 1985 for the signing, the 1984 date is the widely documented one).
  [FOOL] Motley Fool, "If you invested $10,000 in Nike's IPO" (2019): "Nike had its IPO on Dec. 2, 1980."
  [CNBC] CNBC (Sep 5, 2018), what Knight paid for the Swoosh: in 1983 Nike "gifted her Nike stock and a gold
        swoosh ring".
  [AP81] also: the Onitsuka agreement "fell apart in 1972 and ... Blue Ribbon Sports Inc. nearly went bankrupt".
Left out (unconfirmed or conflicting): IPO price per share, Jordan's contract value, Air Jordan first-year sales
($107M-$130M in different sources), the number of shares given to Davidson, the bank's name and any FBI story.
"""
import json, os
from collections import Counter

# ---- Nike filings ($)
REV = {2024: 51_362e6, 2025: 46_309e6, 2026: 46_398e6}          # [K26]
NET = {2024: 5_700e6, 2025: 3_219e6, 2026: 3_108e6}             # [K26]
BRAND_26, WHOLE_26, DIRECT_26 = 45_222e6, 27_453e6, 17_720e6    # [K26]
WHOLE_25, DIRECT_25 = 25_883e6, 18_783e6                        # [K26]
JORDAN_26 = 7_034e6                                             # [K26]
INV_26, AR_26 = 7_501e6, 5_931e6                                # [K26]
EMP_26 = 73_000                                                 # [K26]
SWOOSH_LLC_A = 0.79                                             # [K26]
DIRECT_24, BRAND_24 = 21_519e6, 49_322e6                        # [K24]
DIRECT_17, BRAND_17 = 9_082e6, 32_233e6                         # [K17]
# ---- early years
STAKE = 500                                                     # [IDCH] each partner, 1964
PAIRS_64, SALES_64, SALES_65 = 1_300, 8_000, 20_000             # [IDCH]
SWOOSH_FEE, SWOOSH_YEAR = 35, 1971                              # [NSW]
FIRST_SHOE_PRICE = 16.95                                        # [NSW]
OWN_SHARE_OFFER = 0.51                                          # [KGW]
SETTLEMENT = 400_000                                            # [KGW] reported, approximate
EARLY = {1972: 1.96e6, 1974: 5e6, 1976: 14e6, 1977: 28.7e6}     # [IDCH] ([AP81] for 1977)
FY81_SALES, NI_77, NI_81 = 457.7e6, 1.5e6, 25.9e6               # [AP81]
IPO_SHARES = 2_000_000                                          # [IDCH]
FY84_PROFIT_DROP, Q_LOSS_84, LAYOFFS_84 = 0.30, 2.2e6, 400      # [IDCH] "almost 30 percent", "about 400"

# ---- derived numbers (every spoken one is asserted)
per_pair_64 = SALES_64 / PAIRS_64
growth_77_81 = FY81_SALES / EARLY[1977]
cagr_72_81 = (FY81_SALES / EARLY[1972]) ** (1 / 9) - 1
profit_drop_24_26 = 1 - NET[2026] / NET[2024]
jordan_share = JORDAN_26 / REV[2026]
direct_share = {2017: DIRECT_17 / BRAND_17, 2024: DIRECT_24 / BRAND_24, 2026: DIRECT_26 / BRAND_26}
whole_chg = WHOLE_26 / WHOLE_25 - 1
direct_chg = DIRECT_26 / DIRECT_25 - 1
tied_up = INV_26 + AR_26
years_since_swoosh = 2026 - SWOOSH_YEAR
# illustrative cash-trap example (not Nike's numbers)
COST, PRICE, Y1, Y2 = 10, 15, 1_000, 2_000
y1_outlay, y1_back = COST * Y1, PRICE * Y1
y1_profit = y1_back - y1_outlay
y2_outlay = COST * Y2
short = y2_outlay - y1_back

assert 46.3e9 < REV[2026] < 46.5e9                 # "about forty-six billion" / "$46.4B"
assert 3.1e9 <= NET[2026] < 3.15e9                 # "about three point one billion"
assert 6.1 < per_pair_64 < 6.2                     # "about six dollars a pair"
assert SALES_65 / SALES_64 == 2.5
assert 15.5 < growth_77_81 < 16.5                  # "about sixteen times"
assert 0.8 < cagr_72_81 < 0.85                     # "sales nearly doubled every year" (avg +83%/yr, 1972-81)
assert EARLY[1977] / EARLY[1976] > 2 and EARLY[1976] / EARLY[1974] > 2.7   # doubling / tripling in the 1970s
assert 0.44 < profit_drop_24_26 < 0.46             # "down about forty-five percent"
assert 0.15 < jordan_share < 0.155                 # "about fifteen percent"
assert 7.0e9 < JORDAN_26 < 7.05e9                  # "about seven billion"
assert 0.28 < direct_share[2017] < 0.285           # "twenty-eight percent"
assert 0.435 < direct_share[2024] < 0.44           # "about forty-four percent"
assert 0.39 < direct_share[2026] < 0.395           # "thirty-nine percent"
assert 0.055 < whole_chg < 0.065 and -0.06 < direct_chg < -0.055   # "up six percent" / "down six percent"
assert 13.4e9 < tied_up < 13.45e9                  # "about thirteen point four billion"
assert years_since_swoosh == 55                    # "fifty-five years"
assert y1_profit == 5_000 and y2_outlay == 20_000 and y1_back == 15_000 and short == 5_000
print(f"$/pair 1964 {per_pair_64:.2f} · 77->81 x{growth_77_81:.1f} · CAGR 72-81 {cagr_72_81:.1%} · profit -{profit_drop_24_26:.1%}"
      f" · Jordan {jordan_share:.1%} · direct {direct_share[2017]:.1%}/{direct_share[2024]:.1%}/{direct_share[2026]:.1%}"
      f" · wholesale {whole_chg:+.1%} direct {direct_chg:+.1%} · tied up ${tied_up/1e9:.2f}B")

S = []
def scene(say, **visual):
    S.append({"say": say, "visual": visual})

# ---------------------------------------------------------------- Hook (payoff in the first 10 s, promise, tease;
# the tease pays off in chapter 4: profitable and still short of cash)
scene("Last year, Nykee sold about forty-six billion dollars' worth of shoes, clothes and gear. It started with one man selling Japanese running shoes out of his car.",
      type="count", to=REV[2026] / 1e9, dp=1, prefix="$", suffix="B", label="Nike revenue, fiscal 2026",
      sub="year to May 31, 2026 · Nike 10-K", color="green")
scene("And that famous Swoosh logo? A design student sent Nykee an invoice for thirty-five dollars.",
      type="photo", layout="full", file="assets/photos/nike_swoosh_store_sign.jpg", focus=[0.6, 0.45],
      value=f"${SWOOSH_FEE}", label="what Nike paid for the Swoosh, 1971", color="gold")
scene("Using Nykee's own filings and Phil Knight's memoir, Shoe Dog, we'll follow the whole climb: a coach with a waffle iron, a breakup with its only supplier, a bank that gave up on it, and a bet on a rookie named Michael Jordan.",
      type="timeline", title="Phil Knight's Nike",
      events=[{"when": "1964", "text": "Blue Ribbon\nSports"}, {"when": "1971", "text": "Swoosh +\nwaffle iron"},
              {"when": "1980", "text": "Goes\npublic"}, {"when": "1984", "text": "Signs\nJordan"},
              {"when": "2026", "text": "$46.4B in\nsales"}])
scene("And by the end, you'll see why a company whose sales nearly doubled every year kept running out of cash. It's a trap that can catch your money, too.",
      type="stat", value="2× sales", label="and still short of cash", sub="the growth trap · chapter four", color="gold")

# ---------------------------------------------------------------- 1
scene("Chapter one. The shoe dog.", type="chapter", n=1, title="The shoe dog")
scene("Around nineteen sixty-two, a Stanford business student named Phil Knight wrote a class paper around one question. Can Japanese sports shoes do to German sports shoes what Japanese cameras did to German cameras?",
      type="quote", text="\"Can Japanese sports shoes do to\nGerman sports shoes what Japanese\ncameras did to German cameras?\"",
      first_color="text", color="text", source="Phil Knight's Stanford paper, c. 1962 (as quoted by Nike)")
scene("He went to Japan and won the right to sell Onitsuka Tiger running shoes in the western United States. His Japanese partners expected a real company, so he named one: Blue Ribbon Sports.",
      type="photo", layout="side", file="assets/photos/onitsuka_tiger_mexico66.jpg", focus=[0.5, 0.5],
      value="Tiger", label="the Japanese shoes Knight imported", sub="Onitsuka Tiger (a modern reissue shown)", color="gold")
scene("His partner was his old college track coach, Bill Bowerman. On January twenty-fifth, nineteen sixty-four, they shook hands over lunch in Portland, Oregon. Each put in five hundred dollars.",
      type="stat_grid", title="Blue Ribbon Sports is born",
      items=[{"value": f"${STAKE}", "label": "from Knight", "sub": "the salesman", "color": "green"},
             {"value": f"${STAKE}", "label": "from Bowerman", "sub": "the coach", "color": "blue"},
             {"value": "Jan 25", "label": "1964 handshake", "sub": "lunch in Portland", "color": "gold"}])
scene("Knight sold the shoes himself, in his telling often from the trunk of his car at track meets. In nineteen sixty-four, Blue Ribbon sold thirteen hundred pairs, for eight thousand dollars. About six dollars a pair.",
      type="equation", title="Year one, 1964",
      lines=[{"text": f"{PAIRS_64:,} pairs sold", "color": "muted", "size": 80},
             {"text": f"= ${SALES_64:,} in sales", "color": "green", "size": 120},
             {"text": f"≈ ${per_pair_64:.2f} a pair", "color": "gold", "size": 64}])
scene("The next year, sales reached twenty thousand dollars. Still a side business: Knight kept a day job, including teaching accounting at Portland State University. And every shoe came from one supplier in Japan. That was about to become a problem.",
      type="versus", title="Blue Ribbon Sports' sales",
      left={"label": "1964", "value": f"${SALES_64:,}", "sub": "first year", "color": "blue"},
      right={"label": "1965", "value": f"${SALES_65:,}", "sub": "2.5× in a year", "color": "green"},
      verdict="Growing fast. One supplier.")

# ---------------------------------------------------------------- 2
scene("Chapter two. The breakup, and a thirty-five dollar logo.", type="chapter", n=2, title="The breakup, and a $35 logo")
scene("In nineteen seventy-one, according to records from the later lawsuit, reported by Portland's K G W, an Onitsuka representative offered to buy fifty-one percent of Blue Ribbon. Knight read it as a sign the relationship was ending.",
      type="bullets", title="1971: the supplier problem", color="red",
      items=["Every shoe came from Onitsuka", "Onitsuka offers to buy 51%", "Knight looks for his own factories"])
scene("So Knight lined up his own factories. Nykee's archive says the first shoe with its new logo was made in Mexico. And it wasn't a running shoe. It was a soccer boot, priced at sixteen dollars and ninety-five cents.",
      type="stat", value=f"${FIRST_SHOE_PRICE:.2f}", label="the first Nike shoe: a soccer boot", sub="made in Mexico, 1971 · Nike archive", color="green")
scene("The logo came from Carolyn Davidson, a design student Knight met while teaching at Portland State. She sent an invoice for thirty-five dollars. Knight's verdict, as Nykee tells it: I don't love it, but it will grow on me.",
      type="quote", text="\"Well, I don't love it,\nbut it will grow on me.\"", first_color="text", color="gold",
      source="Phil Knight on the Swoosh, 1971 (Nike's account) · designer paid $35")
scene("The brand was named Nykee, after the Greek goddess of victory. And Davidson wasn't forgotten: in nineteen eighty-three, Nykee gave her a gold Swoosh ring and company shares, according to many later reports.",
      type="stat_grid", title="The brand, 1971",
      items=[{"value": "Nike", "label": "Greek goddess", "sub": "of victory", "color": "green"},
             {"value": f"${SWOOSH_FEE}", "label": "the Swoosh", "sub": "Carolyn Davidson's invoice", "color": "gold"},
             {"value": "1983", "label": "a thank-you", "sub": "gold ring + shares (reported)", "color": "blue"}])
scene("The breakup ended in court. Knight sued Onitsuka in nineteen seventy-three. After a ten-day trial in nineteen seventy-four, the judge sided with him, and K G W reports a settlement of about four hundred thousand dollars. Now Nykee was free. But it needed a shoe nobody else had. That idea started in a kitchen.",
      type="timeline", title="Breaking up with the only supplier",
      events=[{"when": "1971", "text": "Offer to buy\n51%", "color": "red"},
              {"when": "1971", "text": "First Nike\nshoe"},
              {"when": "1973", "text": "Knight sues\nOnitsuka", "color": "gold"},
              {"when": "1974", "text": "Judge sides\nwith Knight"}])

# ---------------------------------------------------------------- 3
scene("Chapter three. The waffle iron.", type="chapter", n=3, title="The waffle iron")
scene("Bill Bowerman coached track at the University of Oregon, and he never stopped tinkering with shoes. In nineteen seventy-one, chasing more grip without more weight, he poured liquid urethane, a rubbery plastic, into his family's waffle iron.",
      type="photo", layout="side", file="assets/photos/hayward_field_eugene.jpg", focus=[0.5, 0.5],
      value="Eugene", label="where Bowerman coached and tested", sub="University of Oregon track", color="green")
scene("The iron glued shut. Nykee's own history says it ruined the couple's wedding present. But the idea worked: a sole covered in little square studs.",
      type="equation", title="Bowerman's kitchen, 1971",
      lines=[{"text": "Waffle iron + liquid urethane", "color": "muted", "size": 80},
             {"text": "= a grippy, studded sole", "color": "green", "size": 110},
             {"text": "(and one ruined wedding present)", "color": "gold", "size": 56}])
scene("Runners wore early versions, nicknamed the Moon Shoe, at the U S Olympic trials in nineteen seventy-two. Bowerman filed a patent that August, granted in February nineteen seventy-four. And in nineteen seventy-five came the Waffle Trainer, which Nykee calls its first blockbuster.",
      type="timeline", title="From kitchen to product",
      events=[{"when": "1971", "text": "Waffle iron\nexperiment"}, {"when": "1972", "text": "Moon Shoe at\nOlympic trials"},
              {"when": "1974", "text": "Patent\ngranted", "color": "gold"}, {"when": "1975", "text": "Waffle\nTrainer"}])
scene("Sales took off. Nykee's own products brought in about two million dollars in nineteen seventy-two. About five million in seventy-four. Fourteen million in seventy-six. And twenty-eight point seven million in seventy-seven.",
      type="columns", title="Blue Ribbon / Nike sales", format="usd", highlight=3, color="green",
      items=[{"label": str(y), "value": v, "display": f"${v / 1e6:.1f}M" if y in (1972, 1977) else f"${v / 1e6:.0f}M"}
             for y, v in EARLY.items()],
      note="Sources: International Directory of Company Histories; AP (1981)")
scene("Sales were exploding. So why did Knight keep running out of money?",
      type="stat", value=f"+{cagr_72_81:.0%}", label="average sales growth a year, 1972–1981", sub="so why no cash?", color="gold")

# ---------------------------------------------------------------- 4
scene("Chapter four. Growing broke.", type="chapter", n=4, title="Growing broke")
scene("Here's the trap. A shoe company pays its factories months before stores pay for the shoes. So every bigger order needs more cash up front, before the profit arrives.",
      type="flywheel", title="Why growth eats cash", center="CASH",
      steps=["Pay the factory", "Ship and wait", "Stores pay later", "Bigger next order"])
scene("Try a simple example. Each pair costs you ten dollars and sells for fifteen. Sell a thousand pairs this year: you pay ten thousand up front, get fifteen thousand back, and make five thousand dollars profit.",
      type="stat_grid", title="Example, year one (illustrative)",
      items=[{"value": f"${y1_outlay:,}", "label": "paid up front", "sub": f"{Y1:,} pairs × ${COST}", "color": "red"},
             {"value": f"${y1_back:,}", "label": "back from stores", "sub": f"{Y1:,} pairs × ${PRICE}", "color": "blue"},
             {"value": f"+${y1_profit:,}", "label": "profit", "sub": "so far so good", "color": "green"}])
scene("Next year, demand doubles to two thousand pairs. Now the factory wants twenty thousand dollars up front. You only have fifteen. You're profitable, and five thousand dollars short.",
      type="versus", title="Example, year two (illustrative)",
      left={"label": "Cash you have", "value": f"${y1_back:,}", "sub": "from year one", "color": "blue"},
      right={"label": "Factory wants", "value": f"${y2_outlay:,}", "sub": f"{Y2:,} pairs × ${COST}", "color": "red"},
      verdict=f"Profitable, and ${short:,} short")
scene("That's the squeeze Knight describes in Shoe Dog. Sales nearly doubled every year, the orders kept getting bigger, and he borrowed as much as banks would lend to pay for them.",
      type="photo", layout="side", file="assets/photos/nike_stockroom_shoeboxes.jpg", focus=[0.5, 0.45],
      value="Cash", label="tied up in boxes of shoes", sub="paid for long before it's sold", color="gold")
scene("In his telling, the banks got nervous. In nineteen seventy-five, his bank dropped the company. Nissho Ee-wai, a Japanese trading company that had financed its shoe orders since nineteen seventy-one, paid off the bank. That's Knight's account; we only have his side of it.",
      type="bullets", title="The 1975 cash crisis (Knight's account)", color="gold",
      items=["1971: Nissho Iwai starts financing orders", "1975: the bank drops the company", "Nissho pays off the bank debt"])
scene("Borrowing kept Nykee alive. But the lasting fix for a cash-hungry company is different. You sell a piece of it.",
      type="equation",
      lines=[{"text": "Borrowed cash must be repaid", "color": "muted", "size": 80},
             {"text": "Selling shares brings cash", "color": "green", "size": 96},
             {"text": "that never has to be paid back", "color": "gold", "size": 72}])

# ---------------------------------------------------------------- 5
scene("Chapter five. Going public, and the Jordan bet.", type="chapter", n=5, title="Going public, and the Jordan bet")
scene("On December second, nineteen eighty, Nykee went public, offering two million shares. Knight kept control with two classes of stock. To this day, Class A shareholders elect three quarters of Nykee's board.",
      type="stat_grid", title="Nike goes public",
      items=[{"value": "Dec 2", "label": "1980 IPO", "sub": "shares sold to the public", "color": "green"},
             {"value": "2M", "label": "shares offered", "sub": "cash for growth", "color": "blue"},
             {"value": "3/4", "label": "of the board", "sub": "elected by Class A", "color": "gold"}])
scene("The Associated Press reported in nineteen eighty-one that sales had grown from twenty-eight point seven million dollars in nineteen seventy-seven to four hundred and fifty-seven point seven million. About sixteen times in four years. Nykee had just passed Adidas as America's top athletic shoe seller.",
      type="table", title="Nike in four years (AP, 1981)",
      header=["", "1977", "Fiscal 1981"],
      rows=[["Sales", "$28.7M", "$457.7M"], ["Net income", "$1.5M", "$25.9M"]],
      col_colors={"1": "muted", "2": "green"})
scene("Then growth stalled. In the year to May nineteen eighty-four, profit fell almost thirty percent. In the three months to November, Nykee lost two point two million dollars. About four hundred workers were laid off.",
      type="stat", value=f"−${Q_LOSS_84 / 1e6:.1f}M", label="Nike's loss, Sept–Nov 1984",
      sub="profit down ~30% in fiscal 1984 · ~400 layoffs", color="red")
scene("In the middle of that slump, Nykee bet big on one player. In nineteen eighty-four it signed a rookie named Michael Jordan. In nineteen eighty-five, the Air Jordan shoe went on sale.",
      type="photo", layout="side", file="assets/photos/air_jordan_1_sneaker.jpg", focus=[0.5, 0.5],
      value="1985", label="the first Air Jordan goes on sale", sub="Jordan signed with Nike in 1984", color="red")
scene("You may have heard the shoe was banned by the N B A. That was Nykee's famous ad. Sneaker historians, including Complex, say the shoe the league objected to was most likely an earlier Nykee model, the Air Ship.",
      type="versus", title="Myth check: the \"banned\" shoe",
      left={"label": "The ad said", "value": "Banned", "sub": "Air Jordan 1", "color": "red"},
      right={"label": "Historians say", "value": "Air Ship", "sub": "most likely (Complex)", "color": "green"},
      verdict="Great marketing. Shaky history.")
scene("Either way, the bet paid off. Last year, Jordan Brand sales were about seven billion dollars, roughly fifteen percent of all Nykee revenue. So what does Nykee look like now, and why is it reversing one of its biggest bets?",
      type="donut", title=f"Nike revenue, fiscal 2026 (${REV[2026] / 1e9:.1f}B)",
      segments=[{"label": "Jordan Brand ($7.0B)", "value": JORDAN_26, "color": "red"},
                {"label": "Everything else", "value": REV[2026] - JORDAN_26, "color": "slate"}],
      center=f"{jordan_share:.0%}", center_sub="Jordan Brand")

# ---------------------------------------------------------------- 6
scene("Chapter six. Nykee today.", type="chapter", n=6, title="Nike today")
scene("In the year to May twenty twenty-six, Nykee's revenue was about forty-six point four billion dollars. Profit was about three point one billion. It employs about seventy-three thousand people.",
      type="stat_grid", title="Nike, fiscal 2026",
      items=[{"value": f"${REV[2026] / 1e9:.1f}B", "label": "revenue", "sub": "year to May 31, 2026", "color": "green"},
             {"value": f"${NET[2026] / 1e9:.1f}B", "label": "net profit", "sub": "after tax", "color": "gold"},
             {"value": f"{EMP_26 // 1000}K", "label": "employees", "sub": "approx.", "color": "blue"}])
scene("But that profit is down about forty-five percent from two years earlier, when Nykee earned five point seven billion. Sales fell too, from about fifty-one point four billion.",
      type="columns", title="Nike net profit by fiscal year", highlight=2, color="blue",
      items=[{"label": f"FY{y}", "value": v, "display": f"${v / 1e9:.1f}B"} for y, v in NET.items()],
      note="Revenue: $51.4B → $46.3B → $46.4B · Source: Nike 10-K, fiscal 2026")
scene("Part of the story is a strategy swing. In twenty seventeen, Nykee announced a push to sell directly to customers, through its own stores and app, and less through other retailers.",
      type="photo", layout="full", file="assets/photos/nike_store_canada.jpg", focus=[0.5, 0.45],
      value="Direct", label="Nike's own stores and app, from 2017", color="green")
scene("Direct sales grew from twenty-eight percent of Nykee brand revenue in fiscal twenty seventeen to about forty-four percent in twenty twenty-four. Since then, they've slipped back to thirty-nine percent.",
      type="share", title="Nike Direct, share of NIKE Brand revenue (10-K)",
      rows=[{"label": "Fiscal 2017", "share": direct_share[2017], "color": "blue", "dp": 0},
            {"label": "Fiscal 2024", "share": direct_share[2024], "color": "green", "dp": 0},
            {"label": "Fiscal 2026", "share": direct_share[2026], "color": "gold", "dp": 0}])
scene("Nykee's latest annual report says it's turning its own online store back into a full-price shop, and reinvesting in wholesale, selling through partner stores again. Last year, wholesale sales rose six percent, while Nykee Direct fell six percent.",
      type="hbars", title="NIKE Brand sales by channel, fiscal 2026",
      items=[{"label": "Wholesale", "value": WHOLE_26, "display": f"${WHOLE_26 / 1e9:.1f}B · +6%", "color": "green"},
             {"label": "Nike Direct", "value": DIRECT_26, "display": f"${DIRECT_26 / 1e9:.1f}B · −6%", "color": "red"}])
scene("Knight himself is now chairman emeritus, and a company he formed still holds about seventy-nine percent of Nykee's Class A shares. So, after more than sixty years of Nykee, what can you actually use?",
      type="photo", layout="side", file="assets/photos/nike_campus_building.jpg", focus=[0.5, 0.5],
      value=f"{SWOOSH_LLC_A:.0%}", label="of Class A shares held by Swoosh, LLC", sub="formed by Knight · Nike 10-K, 2026", color="gold")

# ---------------------------------------------------------------- 7
scene("Chapter seven. Three lessons.", type="chapter", n=7, title="Three lessons")
scene("Lesson one: growth eats cash. Even today, Nykee has about thirteen point four billion dollars tied up in unsold goods and bills stores haven't paid yet. If your side business or your household is growing, plan the cash before the growth, not after.",
      type="equation", title="Lesson 1: Growth eats cash",
      lines=[{"text": "$7.5B inventory + $5.9B owed by stores", "color": "muted", "size": 72},
             {"text": f"= ${tied_up / 1e9:.1f}B waiting to become cash", "color": "gold", "size": 96},
             {"text": "Plan the cash before the growth", "color": "green", "size": 64}])
scene("Lesson two: a brand is earned, not bought. The Swoosh cost thirty-five dollars. Its value came from fifty-five years of products and athletes behind it. Your version is your reputation. It's cheap to start, and it builds every time you keep a promise.",
      type="versus", title="Lesson 2: A brand is earned",
      left={"label": "The logo", "value": f"${SWOOSH_FEE}", "sub": "1971", "color": "blue"},
      right={"label": "What made it count", "value": f"{years_since_swoosh} yrs", "sub": "of products and athletes", "color": "gold"},
      verdict="Keep your promises")
scene("Lesson three: don't depend on one source. Blue Ribbon nearly died when its only supplier turned on it. If all your income comes from one employer or one client, start building a second source, even a small one.",
      type="bullets", title="Lesson 3: Don't depend on one source", color="gold",
      items=["Blue Ribbon: one supplier, nearly died", "You: one employer or one client?", "Build a second source, even a small one"])
scene("And a fair warning about hindsight. Plenty of companies took the same risks and failed. Nykee survived with luck, patient lenders, and a lot of people, from Bowerman and Davidson to its Japanese financiers. Not one genius. A team.",
      type="photo", layout="full", file="assets/photos/nike_world_campus_sign.jpg", focus=[0.5, 0.4],
      value="Not one genius. A team.", label="Knight · Bowerman · Davidson · Nissho Iwai · thousands more", color="gold")
scene("If you learned something, subscribe. We break down how money and business really work, every week.",
      type="cta", lines=["How money", "really works."], sub="Subscribe for weekly breakdowns")

# ---------------------------------------------------------------- checks
types = [s["visual"]["type"] for s in S]
for a, b in zip(S, S[1:]):
    assert a["visual"]["type"] != b["visual"]["type"], ("same visual twice in a row", a["say"][:40])
words = sum(len(s["say"].split()) for s in S)
chapters = [s["visual"]["title"] for s in S if s["visual"]["type"] == "chapter"]
photos = [s["visual"]["file"] for s in S if s["visual"]["type"] == "photo"]
assert 1400 <= words <= 1700, words
assert 40 <= len(S) <= 70, len(S)
assert 6 <= len(chapters) <= 7
assert len(set(types)) >= 10
assert 6 <= len(photos) <= 10 and len(set(photos)) == len(photos), photos
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for p in photos:
    assert os.path.exists(os.path.join(ROOT, p)) and os.path.exists(os.path.join(ROOT, p[:-4] + ".json")), p
# retention: payoff number inside the first ~10 s, and the intro (before chapter 1) under ~60 s of speech
assert S[0]["say"].startswith("Last year, Nykee sold about forty-six billion dollars")
intro_words = sum(len(x["say"].split()) for x in S[:next(i for i, x in enumerate(S) if x["visual"]["type"] == "chapter")])
assert intro_words <= 150, intro_words
LOOPS = ["That was about to become a problem.", "That idea started in a kitchen.",
         "So why did Knight keep running out of money?", "You sell a piece of it.",
         "why is it reversing one of its biggest bets?", "what can you actually use?"]
ch_idx = [i for i, x in enumerate(S) if x["visual"]["type"] == "chapter"]
for i, loop in zip(ch_idx[1:], LOOPS):
    assert S[i - 1]["say"].endswith(loop), (S[i - 1]["say"][-60:], loop)

SOURCES = [
    "Nike Form 10-K, fiscal 2026: https://www.sec.gov/Archives/edgar/data/320187/000032018726000088/nke-20260531.htm",
    "Nike Form 10-K, fiscal 2024: https://www.sec.gov/Archives/edgar/data/320187/000032018724000044/nke-20240531.htm",
    "Nike Form 10-K, fiscal 2017: https://www.sec.gov/Archives/edgar/data/320187/000032018717000090/nke-5312017x10k.htm",
    "Nike, The Handshake That Started It All: https://about.nike.com/en/magazine/the-handshake-that-started-it-all",
    "Nike, The Swoosh logo story: https://about.nike.com/en/stories/nike-swoosh-logo-history",
    "Nike, The true story of the Moon Shoe: https://about.nike.com/en/stories/nike-moon-shoe-waffle-iron-true-history",
    "US Patent 3,793,750 (Bowerman, 1974): https://patents.google.com/patent/US3793750A/en",
    "International Directory of Company Histories, NIKE, Inc.: https://www.encyclopedia.com/books/politics-and-business-magazines/nike-inc-0",
    "AP, Nike's empire grows by leaps and bounds (Oregon Daily Emerald, Oct 2, 1981): https://oregonnews.uoregon.edu/lccn/2004260239/1981-10-02/ed-1/seq-7/",
    "KGW, Lessons from the lawsuit that gave birth to Nike: https://www.kgw.com/article/money/business/ten-business-lessons-from-the-lawsuit-that-gave-birth-to-nike/283-143350858",
    "Motley Fool, If you invested $10,000 in Nike's IPO (IPO date): https://www.fool.com/investing/2019/11/11/if-you-invested-10000-in-nikes-ipo-this-is-how-muc.aspx",
    "CNBC, How much Nike paid for its Swoosh logo: https://www.cnbc.com/2018/09/05/heres-how-much-nikes-billionaire-founder-paid-for-its-swoosh-logo.html",
    "Complex, The true story behind the banned Air Jordan: https://www.complex.com/sneakers/a/marvin-barias/the-true-story-behind-the-banned-air-jordan",
    "Phil Knight, Shoe Dog (Scribner, 2016)",
]

DESCRIPTION = (
    "How did Phil Knight build Nike? This founder story follows Nike from Blue Ribbon Sports, selling Onitsuka "
    "Tiger shoes out of a car, to Bill Bowerman's waffle-iron sole, the $35 Swoosh logo, the cash crunch that "
    "nearly sank a fast-growing company, the 1980 IPO, the Air Jordan bet, and Nike today ($46.4 billion in "
    "sales). Plus three business lessons you can use: growth eats cash, a brand is earned, and don't depend on "
    "one source.\n\n"
    "Nike's fiscal year ends May 31; dollar figures are not adjusted for inflation. Car-trunk sales, the borrowing "
    "and the 1975 bank episode are Phil Knight's own account in Shoe Dog. The 1971 offer for 51% and the lawsuit "
    "settlement are as reported by KGW; the 1983 gift to Carolyn Davidson is widely reported. The \"banned\" Air "
    "Jordan story is Nike's ad; historians say the Air Ship was most likely the shoe the NBA objected to. The "
    "$10/$15 shoe example is illustrative.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in SOURCES) + "\n\n"
    "For education only. Not financial or investment advice.\n\n"
    "#nike #philknight #shoedog #casestudy #business"
)

spec = {
    "id": "L015_nike", "currency": "usd", "voice": "af_heart", "speed": 1.0, "gap": 0.35,
    "badge": "FOUNDER STORY",
    "caption_fix": {"Ee-wai": "Iwai", "Nykee": "Nike"},
    "disclaimer": "Figures: Nike 10-K filings & cited reports · for education, not investment advice",
    "title": "How Phil Knight Built Nike, and Nearly Ran Out of Cash",
    "intro_chapter": "From a car trunk to $46B",
    "thumbnail": {"big": f"${SWOOSH_FEE}", "line": "What Nike's logo cost", "tag": "PHIL KNIGHT'S NIKE", "color": "gold",
                  "photo": {"file": "assets/photos/nike_swoosh_store_sign.jpg", "focus": [0.3, 0.5]}},
    "description": DESCRIPTION,
    "tags": ["phil knight", "nike", "how nike started", "shoe dog", "nike history", "blue ribbon sports",
             "bill bowerman waffle", "nike swoosh 35 dollars", "air jordan history", "founder story",
             "business case study", "cash flow"],
    "localizations": {
        "es": {"title": "Cómo Phil Knight creó Nike y casi se quedó sin caja",
               "summary": "Cómo Phil Knight construyó Nike: de vender zapatillas Onitsuka Tiger desde su coche con "
                          "Blue Ribbon Sports, a la suela waffle de Bill Bowerman, el logo Swoosh de 35 dólares, la "
                          "crisis de caja de una empresa que crecía muy rápido, la salida a bolsa de 1980, la apuesta "
                          "por Air Jordan y la Nike de hoy (46.400 millones de dólares en ventas). Y tres lecciones: "
                          "crecer consume caja, una marca se gana y no dependas de una sola fuente."},
        "pt": {"title": "Como Phil Knight criou a Nike e quase ficou sem caixa",
               "summary": "Como Phil Knight construiu a Nike: de vender tênis Onitsuka Tiger no porta-malas do carro "
                          "com a Blue Ribbon Sports, ao solado waffle de Bill Bowerman, o logo Swoosh de US$ 35, a "
                          "crise de caixa de uma empresa que crescia rápido demais, o IPO de 1980, a aposta no Air "
                          "Jordan e a Nike de hoje (US$ 46,4 bilhões em vendas). E três lições: crescer consome "
                          "caixa, marca se conquista e não dependa de uma única fonte."},
        "hi": {"title": "Phil Knight ने Nike कैसे बनाई, और कैश लगभग ख़त्म हुआ",
               "summary": "Phil Knight ने Nike कैसे बनाई: कार से Onitsuka Tiger जूते बेचने वाली Blue Ribbon Sports से "
                          "लेकर Bill Bowerman के waffle सोल, 35 डॉलर के Swoosh लोगो, तेज़ी से बढ़ती कंपनी के कैश "
                          "संकट, 1980 के IPO, Air Jordan के दांव और आज की Nike (46.4 अरब डॉलर की बिक्री) तक। साथ "
                          "में तीन सबक: ग्रोथ कैश खाती है, ब्रांड कमाया जाता है, और एक ही स्रोत पर निर्भर न रहें।"},
        "id": {"title": "Cara Phil Knight Membangun Nike, Nyaris Kehabisan Kas",
               "summary": "Cara Phil Knight membangun Nike: dari menjual sepatu Onitsuka Tiger dari bagasi mobil lewat "
                          "Blue Ribbon Sports, sol waffle Bill Bowerman, logo Swoosh seharga 35 dolar, krisis kas "
                          "perusahaan yang tumbuh terlalu cepat, IPO 1980, taruhan Air Jordan, hingga Nike hari ini "
                          "(penjualan 46,4 miliar dolar AS). Plus tiga pelajaran: pertumbuhan memakan kas, merek "
                          "harus diraih, dan jangan bergantung pada satu sumber."},
        "de": {"title": "Wie Phil Knight Nike aufbaute und fast pleite war",
               "summary": "Wie Phil Knight Nike aufbaute: vom Verkauf von Onitsuka-Tiger-Schuhen aus dem Kofferraum "
                          "(Blue Ribbon Sports) über Bill Bowermans Waffelsohle, das Swoosh-Logo für 35 Dollar, die "
                          "Geldknappheit trotz rasantem Wachstum, den Börsengang 1980 und die Air-Jordan-Wette bis "
                          "zu Nike heute (46,4 Mrd. Dollar Umsatz). Dazu drei Lektionen: Wachstum frisst Cash, eine "
                          "Marke muss man sich verdienen, und verlass dich nie auf nur eine Quelle."},
        "fr": {"title": "Comment Phil Knight a bâti Nike, à court de cash",
               "summary": "Comment Phil Knight a construit Nike : des chaussures Onitsuka Tiger vendues depuis le "
                          "coffre de sa voiture (Blue Ribbon Sports) à la semelle gaufrée de Bill Bowerman, au logo "
                          "Swoosh à 35 dollars, à la crise de trésorerie d'une entreprise en forte croissance, à "
                          "l'introduction en bourse de 1980, au pari Air Jordan et à Nike aujourd'hui (46,4 Md$ de "
                          "ventes). Et trois leçons : la croissance consomme du cash, une marque se mérite, et ne "
                          "dépendez jamais d'une seule source."},
    },
    "scenes": S,
}
assert len(spec["title"]) < 60, len(spec["title"])
assert spec["title"].startswith("How Phil Knight Built Nike")
assert len(spec["thumbnail"]["big"]) <= 6 and len(spec["thumbnail"]["line"]) <= 22
assert all(len(l["title"]) <= 60 for l in spec["localizations"].values())
assert len(DESCRIPTION.encode()) < 4000, len(DESCRIPTION.encode())

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "L015_nike.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out, len(S), "scenes,", words, "words,", len(chapters), "chapters, intro", intro_words, "words, title",
      len(spec["title"]), "chars,", len(photos), "photos")
print("types:", dict(Counter(types)))
