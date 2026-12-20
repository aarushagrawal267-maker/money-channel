"""L023_netflix_blockbuster: every figure the film may show or say.

REMAKE of L010_netflix_blockbuster (owner order, 15 Dec 2026: no new research). Constants, source comments, derived
numbers and asserts are copied VERBATIM from pipeline/specs/L010_netflix_blockbuster.py (sources checked there on
2026-11-22) between the two ==== markers below; nothing is added there. Below the second marker: film-only checks
(on-screen rounded forms, token counts, labels): arithmetic on those same figures, every one asserted.
Importing this module re-runs every assert.

Old spec docstring (verbatim):

Sources (checked 2026-11-22). Dollar figures in $ unless noted.
  [BQ]  Blockbuster Form 10-Q, Q1 2000 (filed 2000): extended viewing fees (late fees) in Q1 1999 were
        $179.4M = 16.1% of total revenues.
  [WP]  UPI, "Late fees key to movie rental business" (Aug 30, 2003), citing the Washington Post: late fees were
        16% of Blockbuster's revenue in 2000, the last year it disclosed them.
  [B00] Blockbuster FY2000 Form 10-K405 (filed Mar 29, 2001): revenue $4,960.1M; 7,677 stores at Dec 31, 2000.
  [B04] Blockbuster FY2004 Form 10-K (filed Mar 29, 2005): revenue $6,053.2M (its highest); 9,094 stores in the US,
        its territories and 24 other countries; ~84,300 employees; BLOCKBUSTER Online US launch Aug 2004;
        late fees dropped Jan 1, 2005 at 4,500+ company-operated US stores; late fees would have contributed an
        estimated $400M-$450M of 2005 revenue.
  [B06] Blockbuster FY2006 Form 10-K (filed Mar 1, 2007): Total Access introduced Nov 1, 2006 (return online
        rentals to a store for a free in-store rental); ~2.2M online subscribers at end of 2006; the no-late-fees
        program addressed "our most prevalent customer complaint".
  [B07] Blockbuster FY2007 Form 10-K (filed Mar 6, 2008): Total Access restructured in Q3 2007 into plans with a
        limited number of in-store exchanges; price increase on all Total Access plans effective Dec 27, 2007.
  [B09] Blockbuster FY2009 Form 10-K (filed Mar 16, 2010): revenue 2005-2009 (as restated there); 2009 net loss
        $558.2M; stores 7,830 / 7,405 / 6,520 at end of 2007 / 2008 / 2009; "substantial doubt about our ability
        to continue as a going concern".
  [KEY] Blockbuster press release, Jul 2, 2007: James W. Keyes named chairman and CEO, succeeding John Antioco.
  [HBR] John Antioco, "Blockbuster's Former CEO on Sparring with an Activist Shareholder", Harvard Business
        Review, April 2011 (his clash with board member Carl Icahn over strategy and spending).
  [S1]  Netflix Form S-1 (filed Mar 6, 2002): incorporated Aug 1997; website launched Apr 1998; subscription
        launched Sept 1999 ($19.95/month, 3 titles out, "no due dates, late fees or shipping charges");
        2000 revenue $35.894M, net loss $57.363M; 292 thousand subscribers at end of 2000.
  [N07] Netflix press release, Jan 16, 2007: "Watch Now" streaming, about 1,000 titles, over 70,000 DVD titles,
        at no additional cost.
  [N09] Netflix FY2009 Form 10-K: revenue 2005-2009; subscribers at year end 2005-2009; 2009 net income $115.86M.
  [N25] Netflix Q4 2025 shareholder letter (Jan 20, 2026): 2025 revenue $45,183,036K; crossed 325M paid
        memberships (Netflix no longer reports member counts every quarter; this is its latest figure).
  [N26] Netflix Q3 2026 shareholder letter (Oct 20, 2026): Q3 2026 income statement; operating margin 34.6%
        (28.2% in Q3 2025); 2026 revenue forecast $51.1B.
  [N25Q3] Netflix Q3 2025 shareholder letter (Oct 21, 2025): Q3 2025 operating margin was pulled down by a
        one-off ~$619M expense from a tax dispute in Brazil (Netflix had guided ~31.5% before it).
  [M]   The 2000 meeting: Marc Randolph, "That Will Never Work" (2019) and Reed Hastings & Erin Meyer,
        "No Rules Rules" (2020), as reported by Marketplace (Sep 8, 2020) and The Independent (Feb 7, 2022);
        Antioco's response in a LinkedIn post, reported by Next TV (Jun 3, 2022) and Newsweek's fact check.
        Accounts differ: the founders say they offered Netflix for $50M and were turned down; Antioco says he
        was not at a meeting where a sale came up, that Netflix came to pitch a partnership and made an
        "off-the-cuff offer", and that serious merger talks came only in early 2007.
  [O]   Origin story: CNBC (May 23, 2017): Hastings' $40 "Apollo 13" late fee; Randolph calls it a
        "convenient fiction".
  [CH]  AFP via phys.org (Sep 23, 2010): Chapter 11 filing, nearly $1B of debt, some 3,000 US stores;
        "Netflix, which claims more than 15 million members".
  [D]   AFP via phys.org (Apr 6, 2011) and Bloomberg (Apr 26, 2011): Dish Network won the auction with a
        $320M bid.
  [DVD] NPR (Apr 18, 2023) and CBS News: Netflix's DVD-by-mail service mailed its last discs Sept 29, 2023.
  [BE]  Fortune (Mar 7, 2019): corporate stores closed in 2014; with the Perth, Australia store closing, the
        independently owned store in Bend, Oregon is the last Blockbuster on Earth.
Left out (not confirmed from a primary or reputable source): exact meeting date and floor, the claim that
Netflix itself charged late fees early on, Blockbuster's 2000 net result, Total Access subscriber peak.
"""
# ==================================================================== VERBATIM from pipeline/specs/L010_netflix_blockbuster.py
# ---- Blockbuster
BB_LATE_SHARE_Q1_99 = 0.161            # [BQ]
BB_LATE_Q1_99 = 179.4e6                # [BQ]
BB_LATE_SHARE_2000 = 0.16              # [WP]
BB_REV = {2000: 4_960.1e6, 2004: 6_053.2e6}                                       # [B00] [B04]
BB_REV_0509 = {2005: 5_551.1e6, 2006: 5_337.6e6, 2007: 5_314.0e6, 2008: 5_065.4e6, 2009: 4_062.4e6}  # [B09]
BB_STORES = {2000: 7_677, 2004: 9_094, 2006: 8_360, 2007: 7_830, 2008: 7_405, 2009: 6_520}  # [B00][B04][B06][B09]
BB_EMPLOYEES_2004 = 84_300             # [B04]
BB_LATE_FEES_2005_EST = (400e6, 450e6) # [B04]
BB_ONLINE_SUBS_2006 = 2.2e6            # [B06]
BB_NET_LOSS_2009 = 558.2e6             # [B09]
BB_DEBT_2010 = 1e9                     # [CH] "nearly one billion"
BB_US_STORES_2010 = 3000               # [CH] "some 3,000"
DISH_BID = 320e6                       # [D]
# ---- Netflix
NF_PRICE_1999 = 19.95                  # [S1]
NF_REV_2000, NF_LOSS_2000 = 35.894e6, 57.363e6   # [S1]
NF_SUBS = {2000: 292e3, 2005: 4_179e3, 2006: 6_316e3, 2007: 7_479e3, 2008: 9_390e3, 2009: 12_268e3}  # [S1] [N09]
NF_REV_0509 = {2005: 682.213e6, 2006: 996.660e6, 2007: 1_205.340e6, 2008: 1_364.661e6, 2009: 1_670.269e6}  # [N09]
NF_NET_INC_2009 = 115.860e6            # [N09]
STREAM_TITLES, DVD_TITLES = 1_000, 70_000          # [N07]
NF_REV_2025 = 45_183_036e3             # [N25]
NF_PAID_MEMBERS = 325e6                # [N25] "crossed 325M"
NF_REV_2026_FCST = 51.1e9              # [N26]
Q3 = dict(rev=12_874_176e3, cor=6_079_016e3, sm=837_051e3, td=1_033_142e3, ga=466_367e3, op=4_458_600e3)  # [N26]
NF_MARGIN_Q3_26, NF_MARGIN_Q3_25 = 0.346, 0.282    # [N26]
OFFER = 50e6                           # [M]

# ---- derived numbers (every spoken one is asserted)
late_2000 = BB_LATE_SHARE_2000 * BB_REV[2000]
size_ratio = BB_REV[2000] / NF_REV_2000
nf_vs_bb_peak = NF_REV_2025 / BB_REV[2004]
rev_per_hour = NF_REV_2025 / (365 * 24)
hours_for_offer = OFFER / rev_per_hour
q3_vs_bb_peak = Q3["rev"] / BB_REV[2004]
q3_margin = Q3["op"] / Q3["rev"]
subs_growth = NF_SUBS[2009] / NF_SUBS[2000]

assert abs(Q3["rev"] - Q3["cor"] - Q3["sm"] - Q3["td"] - Q3["ga"] - Q3["op"]) < 1e3   # statement ties out
assert abs(q3_margin - NF_MARGIN_Q3_26) < 0.001
assert abs(BB_LATE_Q1_99 / BB_LATE_SHARE_Q1_99 - 1.114e9) < 5e6   # Q1 1999 revenue ≈ $1.11B, consistent
assert 790e6 < late_2000 < 800e6         # "nearly eight hundred million dollars"
assert 135 < size_ratio < 140            # "about a hundred and forty times"
assert 7.4 < nf_vs_bb_peak < 7.5         # "more than seven times"
assert 9.5 < hours_for_offer < 10        # "less than ten hours"
assert 2.1 < q3_vs_bb_peak < 2.2         # "more than twice"
assert 6.0e9 < BB_REV[2004] < 6.1e9      # "just over six billion"
assert BB_REV[2004] == max(list(BB_REV.values()) + list(BB_REV_0509.values()))   # best year in our data
assert 45.1e9 < NF_REV_2025 < 45.3e9     # "about forty-five billion"
assert 4.4e9 < Q3["op"] < 4.5e9          # "about four and a half billion"
assert 12.8e9 < Q3["rev"] < 12.9e9       # "twelve point nine billion"
assert 40 < subs_growth < 43             # "about forty times"
assert BB_STORES[2004] - BB_STORES[2009] > 2500
print(f"late fees 2000 ${late_2000/1e6:.0f}M · size {size_ratio:.0f}x · NF/BB peak {nf_vs_bb_peak:.2f}x · "
      f"$50M every {hours_for_offer:.1f} h · Q3/BB peak {q3_vs_bb_peak:.2f}x · subs x{subs_growth:.0f}")
SOURCES = [
    "Blockbuster Form 10-Q, Q1 2000 (late fees 16.1% of Q1 1999 revenue): https://www.sec.gov/Archives/edgar/data/1085734/000093066100001267/0000930661-00-001267.txt",
    "UPI, Late fees key to movie rental business (Aug 30, 2003), citing the Washington Post: https://www.upi.com/Business_News/2003/08/30/Late-fees-key-to-movie-rental-business/16201062257151/",
    "Blockbuster Form 10-K405 for 2000 (revenue, stores): https://www.sec.gov/Archives/edgar/data/1085734/000093066101000794/0000930661-01-000794-0001.txt",
    "Blockbuster Form 10-K for 2004 (revenue, stores, late fees): https://www.sec.gov/Archives/edgar/data/1085734/000119312505063510/d10k.htm",
    "Blockbuster Form 10-K for 2006 (Total Access, subscribers): https://www.sec.gov/Archives/edgar/data/1085734/000119312507044360/d10k.htm",
    "Blockbuster Form 10-K for 2007 (Total Access plan and price changes): https://www.sec.gov/Archives/edgar/data/1085734/000119312508048757/d10k.htm",
    "Blockbuster Form 10-K for 2009 (revenue, 2009 loss, going concern): https://www.sec.gov/Archives/edgar/data/1085734/000119312510058339/d10k.htm",
    "Netflix Form S-1 (Mar 2002): https://www.sec.gov/Archives/edgar/data/1065280/000101287002001044/ds1.txt",
    "Netflix, instant streaming launch (Jan 16, 2007): https://about.netflix.com/en/news/netflix-offers-subscribers-the-option-of-instantly-watching-movies-on-their",
    "Netflix Form 10-K for 2009 (revenue, subscribers, profit 2005-2009): https://www.sec.gov/Archives/edgar/data/1065280/000119312510036181/d10k.htm",
    "Netflix Q4 2025 shareholder letter (Jan 20, 2026): https://s22.q4cdn.com/959853165/files/doc_financials/2025/q4/FINAL-Q4-25-Shareholder-Letter.pdf",
    "Netflix Q3 2026 shareholder letter (Oct 20, 2026): https://s22.q4cdn.com/959853165/files/doc_financials/2026/q3/FINAL-Q3-26-Shareholder-Letter.pdf",
    "Netflix Q3 2025 shareholder letter (Oct 21, 2025; one-off Brazilian tax expense that lowered Q3 2025 operating margin)",
    "Marc Randolph, That Will Never Work (2019); Reed Hastings & Erin Meyer, No Rules Rules (2020); see Marketplace (Sep 8, 2020): https://www.marketplace.org/story/2020/09/08/ceo-reed-hastings-on-how-netflix-beat-blockbuster",
    "John Antioco's response, Next TV (Jun 3, 2022): https://www.nexttv.com/news/blockbusters-famous-netflix-2002-rebuff-that-didnt-happen-says-video-chains-former-ceo",
    "John Antioco, Blockbuster's Former CEO on Sparring with an Activist Shareholder, Harvard Business Review (April 2011)",
    "CNBC, Reed Hastings on how Netflix was born (May 23, 2017): https://www.cnbc.com/2017/05/23/netflix-ceo-reed-hastings-on-how-the-company-was-born.html",
    "AFP, Blockbuster files for bankruptcy (Sep 23, 2010): https://phys.org/news/2010-09-blockbuster-bankruptcy.html",
    "AFP, Dish Network buys Blockbuster for $320mn (Apr 6, 2011): https://phys.org/news/2011-04-dish-network-blockbuster-320mn.html",
    "NPR, Netflix ends DVD-by-mail service (Apr 18, 2023): https://www.npr.org/2023/04/18/1170740799/netflix-ends-dvd-by-mail-service",
    "Fortune, The last Blockbuster on Earth (Mar 7, 2019): https://fortune.com/2019/03/07/last-blockbuster-on-earth/",
]
# ==================================================================== end of the verbatim block

# ==================================================================== film-only checks (stage 1, 20 Dec 2026)
# Arithmetic and on-screen forms of the figures above; no new data. Every string that goes on screen is built here.
def B(v, d=2):
    """$ billions on screen: B(4_960.1e6) = '$4.96B'"""
    return f"${v / 1e9:.{d}f}B"


def M(v, d=1):
    """$ millions on screen: M(35.894e6) = '$35.9M'"""
    return f"${v / 1e6:.{d}f}M"


# ---- the film's unit (second motif): ONE TOKEN = $100M of revenue (or profit / loss / fees).
# Blockbuster's tokens are rental CASES, Netflix's are DISCS (shapes, not brand colours, tell them apart).
TOKEN = 100e6
UNIT = "ONE TOKEN = $100M"
UNIT_LONG = "ONE CASE OR DISC = $100M"


def tokens(v):
    """value -> tokens (may be fractional: drawn as a part-filled token)"""
    return v / TOKEN


NF25_TOK = round(tokens(NF_REV_2025))                   # 452 discs = $45.2B (2025)
BB04_TOK = round(tokens(BB_REV[2004]), 1)               # 60.5 cases = $6.05B (2004, its best year)
BB00_TOK = round(tokens(BB_REV[2000]), 1)               # 49.6 cases (2000)
NF00_TOK = round(tokens(NF_REV_2000), 2)                # 0.36 of a disc (2000)
OFFER_TOK = tokens(OFFER)                               # 0.5: the $50M price is half a disc
LATE00_TOK = round(tokens(late_2000), 1)                # 7.9 cases of late fees (2000, estimate)
LATE99_TOK = round(tokens(BB_LATE_Q1_99), 1)            # 1.8 cases in one quarter (Q1 1999)
FEES05_TOK = (tokens(BB_LATE_FEES_2005_EST[0]), tokens(BB_LATE_FEES_2005_EST[1]))   # 4 .. 4.5 cases given up
DISH_TOK = tokens(DISH_BID)                             # 3.2 cases
Q3_TOK = round(tokens(Q3["rev"]))                       # 129 discs in one quarter (Jul-Sep 2026)
assert NF25_TOK == 452 and BB04_TOK == 60.5 and BB00_TOK == 49.6 and NF00_TOK == 0.36 and OFFER_TOK == 0.5
assert LATE00_TOK == 7.9 and LATE99_TOK == 1.8 and FEES05_TOK == (4.0, 4.5) and abs(DISH_TOK - 3.2) < 1e-9
assert Q3_TOK == 129 and Q3_TOK > 2 * BB04_TOK                          # "more than twice" in tokens too

# ---- ch1: the hook (2000, 2010, today)
OFFER_S = "$50M"
assert OFFER == 50e6 and OFFER_S == f"${OFFER / 1e6:.0f}M"
NF25_S, BB04_S = B(NF_REV_2025, 1), B(BB_REV[2004])                   # "$45.2B", "$6.05B"
assert NF25_S == "$45.2B" and BB04_S == "$6.05B"
X_PEAK = f"{nf_vs_bb_peak:.1f}×"                                       # "7.5×" ("more than seven times": 7.46)
assert X_PEAK == "7.5×" and nf_vs_bb_peak > 7
BANKRUPT_DATE = "SEPT 23, 2010"                                        # [CH] (spoken in ch5; on screen in ch1 B)
assert 2010 - 2000 == 10                                               # "Ten years later"
NF00_S, NF00_LOSS_S, BB00_S = M(NF_REV_2000), "−" + M(NF_LOSS_2000), B(BB_REV[2000])   # "$35.9M", "−$57.4M", "$4.96B"
assert (NF00_S, NF00_LOSS_S, BB00_S) == ("$35.9M", "−$57.4M", "$4.96B")
assert NF_LOSS_2000 > NF_REV_2000                                      # "money-losing": lost more than it took in
FOUNDED, SITE_LAUNCH, SUB_LAUNCH = "AUG 1997", "APRIL 1998", "SEPT 1999"   # [S1]
LEGEND_FEE = 40                                                        # [O] the "$40 Apollo 13" late fee (disputed)
Q_FICTION = "a convenient fiction"                                     # [O] Randolph, via CNBC (May 23, 2017)
SRC_FICTION = "MARC RANDOLPH, AS REPORTED BY CNBC, MAY 23, 2017"

# ---- ch2: the late fee (1998-1999)
LATE99_PCT = f"{BB_LATE_SHARE_Q1_99 * 100:.1f}%"                       # "16.1%" (spoken "sixteen percent")
LATE99_S = M(BB_LATE_Q1_99)                                            # "$179.4M" ("nearly a hundred and eighty million")
assert LATE99_PCT == "16.1%" and LATE99_S == "$179.4M" and 170e6 < BB_LATE_Q1_99 < 180e6
Q99_REV = BB_LATE_Q1_99 / BB_LATE_SHARE_Q1_99                          # ≈ $1.11B of revenue that quarter (old assert)
Q_COMPLAINT = "our most prevalent customer complaint"                  # [B06], the no-late-fees program
Q_SUBSCRIPTION = "no due dates, late fees or shipping charges"         # [S1]
PRICE_S, TITLES_OUT = f"${NF_PRICE_1999:.2f}", 3                       # "$19.95", 3 titles out at a time [S1]
assert PRICE_S == "$19.95"
SRC_10Q = "BLOCKBUSTER FORM 10-Q, Q1 2000 · FIGURES FOR JAN–MAR 1999"
SRC_10K06 = "BLOCKBUSTER 10-K FOR 2006 (FILED MAR 1, 2007)"

# ---- ch3: the meeting (2000)
LATE00_S = f"≈ ${late_2000 / 1e6:.0f}M"                                # "≈ $794M" (estimate: 16% × $4.96B)
assert LATE00_S == "≈ $794M"
LATE00_PCT = f"{BB_LATE_SHARE_2000 * 100:.0f}%"                        # "16%"
STORES00 = f"{BB_STORES[2000]:,}"                                      # "7,677"
assert STORES00 == "7,677" and BB_STORES[2000] > 7_600                 # "over seven thousand six hundred"
X_SIZE = f"{size_ratio:.0f}×"                                          # "138×" (spoken "more like a hundred and forty")
assert X_SIZE == "138×"
SUBS00 = f"{NF_SUBS[2000] / 1e3:.0f}K"                                 # "292K"
assert SUBS00 == "292K"
SRC_WP = "WASHINGTON POST, VIA UPI, AUG 30, 2003"
SRC_BOOKS = "MARC RANDOLPH, THAT WILL NEVER WORK (2019) · REED HASTINGS & ERIN MEYER, NO RULES RULES (2020)"
SRC_ANTIOCO = "JOHN ANTIOCO, LINKEDIN POST, AS REPORTED BY NEXT TV, JUN 3, 2022"
TAKE1 = "PER NETFLIX'S FOUNDERS"                                       # [M] both founders' books
TAKE2 = "PER BLOCKBUSTER'S CEO, JOHN ANTIOCO"                          # [M] his LinkedIn post
Q_OFF_CUFF = "off-the-cuff offer"                                      # [M] Antioco's words, as reported

# ---- ch4: the fight back (2004-2007)
STORES04, EMP04 = f"{BB_STORES[2004]:,}", f"{BB_EMPLOYEES_2004:,}"     # "9,094", "84,300"
assert STORES04 == "9,094" and EMP04 == "84,300" and round(BB_STORES[2004], -2) == 9_100   # "about nine thousand one hundred"
COUNTRIES = 24                                                         # [B04] "the US, its territories and 24 other countries"
FEES05_S = f"${BB_LATE_FEES_2005_EST[0] / 1e6:.0f}M–${BB_LATE_FEES_2005_EST[1] / 1e6:.0f}M"   # "$400M–$450M"
assert FEES05_S == "$400M–$450M"
STORES_NOFEE = "4,500+"                                                # [B04] company-operated US stores
ONLINE06 = f"{BB_ONLINE_SUBS_2006 / 1e6:.1f}M"                         # "2.2M"
NFSUBS06 = f"{NF_SUBS[2006] / 1e6:.1f}M"                               # "6.3M"
assert (ONLINE06, NFSUBS06) == ("2.2M", "6.3M")
DATES_04 = dict(online="AUG 2004", nofee="JAN 1, 2005", total="NOV 1, 2006", watch="JAN 16, 2007")   # [B04] [B06] [N07]
STREAM_S, DVD_S = f"~{STREAM_TITLES:,}", f"{DVD_TITLES:,}+"            # "~1,000", "70,000+"

# ---- ch5: the blink and the fall (2007-2019)
KEYES_DATE = "JUL 2, 2007"                                             # [KEY]
PRICE_UP_DATE = "DEC 27, 2007"                                         # [B07]
BB05_S, BB09_S = B(BB_REV_0509[2005]), B(BB_REV_0509[2009])            # "$5.55B", "$4.06B"
NF05_S, NF09_S = f"${NF_REV_0509[2005] / 1e6:.0f}M", B(NF_REV_0509[2009])   # "$682M", "$1.67B"
assert (BB05_S, BB09_S, NF05_S, NF09_S) == ("$5.55B", "$4.06B", "$682M", "$1.67B")
assert NF_REV_0509[2005] < 700e6 and 1.6e9 < NF_REV_0509[2009] < 1.7e9   # "under seven hundred million", "almost one point seven billion"
assert 5.5e9 < BB_REV_0509[2005] < 5.6e9 and 4.0e9 < BB_REV_0509[2009] < 4.1e9   # "about five and a half", "about four billion"
STORES09 = f"{BB_STORES[2009]:,}"                                      # "6,520" ("about six thousand five hundred")
assert STORES09 == "6,520" and BB_STORES[2004] > 9_000
LOSS09_S, PROFIT09_S = "−" + M(BB_NET_LOSS_2009), "+" + M(NF_NET_INC_2009)   # "−$558.2M", "+$115.9M"
assert (LOSS09_S, PROFIT09_S) == ("−$558.2M", "+$115.9M") and round(NF_NET_INC_2009 / 1e6) == 116
Q_GOING_CONCERN = "substantial doubt about our ability to continue as a going concern"   # [B09]
DEBT10_S, STORES10_S, NFMEM10_S = "~$1B", "~3,000", "15M+"            # [CH] "nearly one billion", "some 3,000", "more than 15 million"
DISH_S = f"${DISH_BID / 1e6:.0f}M"                                     # "$320M"
assert DISH_S == "$320M"
CLOSED_ALL, LAST_STORE = 2014, 2019                                    # [BE]

# ---- ch6: Netflix today and the lessons; the finale
MEMBERS25 = f"{NF_PAID_MEMBERS / 1e6:.0f}M+"                           # "325M+" (crossed)
assert MEMBERS25 == "325M+"
DVD_LAST = "SEPT 29, 2023"                                             # [DVD]
assert 2023 - 1998 == 25                                               # "after twenty-five years" (site launched 1998)
Q3_REV_S, Q3_OP_S = B(Q3["rev"], 1), B(Q3["op"], 1)                    # "$12.9B", "$4.5B"
assert (Q3_REV_S, Q3_OP_S) == ("$12.9B", "$4.5B")
Q3_PARTS = [("REVENUE", Q3["rev"]), ("SHOWS + DELIVERY", -Q3["cor"]), ("MARKETING", -Q3["sm"]), ("TECHNOLOGY", -Q3["td"]),
            ("ADMIN", -Q3["ga"]), ("OPERATING PROFIT", Q3["op"])]       # the old spec's waterfall
MARGIN_S = f"{NF_MARGIN_Q3_26 * 100:.1f}%"                             # "34.6%" ("about thirty-five cents")
assert MARGIN_S == "34.6%" and round(q3_margin * 100) == 35
X_Q3 = f"{q3_vs_bb_peak:.1f}×"                                         # "2.1×"
assert X_Q3 == "2.1×"
SUBS09 = f"{NF_SUBS[2009] / 1e6:.1f}M"                                 # "12.3M"
X_SUBS = f"{subs_growth:.0f}×"                                         # "42×" ("about forty times")
assert (SUBS09, X_SUBS) == ("12.3M", "42×")
PER_HOUR_S = f"≈ ${rev_per_hour / 1e6:.1f}M AN HOUR"                   # "≈ $5.2M AN HOUR"
HOURS_S = f"{hours_for_offer:.1f} HOURS"                               # "9.7 HOURS" ("less than ten hours")
assert PER_HOUR_S == "≈ $5.2M AN HOUR" and HOURS_S == "9.7 HOURS" and 365 * 24 == 8_760

# ---- the reels (chapters): title signs where a reel starts, the editor's note where it ends
REELS = {1: ("REEL 1", "THE $50M NO", "2000 · AND HOW IT STARTED"),
         2: ("REEL 2", "THE LATE FEE", "1998–1999"),
         3: ("REEL 3", "THE MEETING", "DALLAS · 2000"),
         4: ("REEL 4", "THE FIGHT BACK", "2004–2007"),
         5: ("REEL 5", "THE BLINK", "2007–2019"),
         6: ("REEL 6", "THE LESSONS", "TODAY")}
PAYOFF = {1: ("THE $50M NO", "THE MISTAKE CAME LATER"),
          2: ("LATE FEES", f"{LATE99_PCT} OF REVENUE"),
          3: ("TWO VERSIONS", "ONE ANSWER: NO"),
          4: ("THE FIGHT BACK", f"{FEES05_S} GIVEN UP"),
          5: ("THE MISTAKE", "IT BLINKED"),                  # stage 4: was THE REAL MISTAKE · IT PULLED BACK (= lines 85-86)
          6: ("THE $50M ASKING PRICE", f"≈ EVERY {HOURS_S}")}   # stage 4: the accent lands on "ten hours" (finale)

# ---- labels that go on screen next to their figures
BY_THEIR_ACCOUNT = "BY THEIR ACCOUNT · ACCOUNTS DIFFER"
DISCLAIMER = "FIGURES: COMPANY FILINGS & REPORTS · FOR EDUCATION, NOT INVESTMENT ADVICE"
SRC_S1 = "NETFLIX FORM S-1 (MAR 2002)"
SRC_N25 = "NETFLIX Q4 2025 SHAREHOLDER LETTER (JAN 20, 2026)"
SRC_B04 = "BLOCKBUSTER 10-K FOR 2004"
SRC_BE = "FORTUNE, MAR 7, 2019"
ESTIMATE = "ESTIMATE: 16% × $4.96B (2000 REVENUE)"
assert ESTIMATE.endswith(f"× {BB00_S} (2000 REVENUE)") and ESTIMATE.startswith(f"ESTIMATE: {LATE00_PCT}")

# ==================================================================== film-only checks (stage 2, 20 Dec 2026: chapters 2-3)
# ---- ch2 B: the quarter in tokens (Q1 1999 revenue is implied by the 10-Q's two figures: $179.4M = 16.1%)
Q99_TOK = round(tokens(Q99_REV), 1)                                    # 11.1 cases: all revenue, Jan-Mar 1999
Q99_S = "≈ " + B(Q99_REV)                                              # "≈ $1.11B" (implied: $179.4M ÷ 16.1%)
assert Q99_TOK == 11.1 and Q99_S == "≈ $1.11B"
assert abs(LATE99_TOK / Q99_TOK - BB_LATE_SHARE_Q1_99) < 0.002          # 1.8 of 11.1 cases = 16.2% ≈ 16.1%
Q99_IMPLIED = f"{LATE99_S} ÷ {LATE99_PCT}"                             # "$179.4M ÷ 16.1%"
MONTHS_Q = 3                                                           # "in just three months" (Jan-Mar)
# ---- ch2 D: the subscription
SUB_PRICE_S = f"{PRICE_S} A MONTH"                                     # "$19.95 A MONTH"
assert SUB_PRICE_S == "$19.95 A MONTH" and TITLES_OUT == 3
SRC_S1_SUB = "NETFLIX FORM S-1 (MAR 2002)"
# ---- ch3 A: 2000 in tokens; the late-fee share as tokens
assert abs(LATE00_TOK / BB00_TOK - BB_LATE_SHARE_2000) < 0.002         # 7.9 of 49.6 cases = 15.9% ≈ 16%
# ---- ch3 B: Netflix's 2000 loss as a part of one disc
LOSS00_TOK = round(tokens(NF_LOSS_2000), 2)                            # 0.57 of a disc
assert LOSS00_TOK == 0.57 and LOSS00_TOK > NF00_TOK                    # it lost more than it took in
NF_STORES00 = 0                                                        # "no stores at all" (DVDs by mail) [S1]
# ---- ch3 C: what Hastings said vs the real ratio (the quote is the old spec's scene, No Rules Rules, 2020)
Q_SIZE = ("Blockbuster is a thousand", "times our size.")              # the old spec's wording (shown on screen only as reported
SRC_SIZE = "REED HASTINGS (WITH ERIN MEYER), NO RULES RULES, 2020"      # speech, not as a verbatim quote: no source comment has it)
SRC_SIZE_CARD = "AS HE TELLS IT  ·  NO RULES RULES (2020)"
SIZE_LINE = "BLOCKBUSTER: 1,000× OUR SIZE"                               # the card's line (his claim, paraphrased)
SAID_X = 1000
SAID_X_S = f"{SAID_X:,}×"                                              # "1,000×" (his words)
assert SAID_X_S == "1,000×" and SAID_X / size_ratio > 7                # the line overstated it about 7 times
assert SAID_X_S in "BLOCKBUSTER: 1,000× OUR SIZE"
assert round(size_ratio, -1) == 140                                    # "more like a hundred and forty"
# ---- ch3 D / E: the two takes (sources on screen)
SRC_TAKE1 = ("MARC RANDOLPH, THAT WILL NEVER WORK (2019)", "REED HASTINGS & ERIN MEYER, NO RULES RULES (2020)")
SRC_TAKE2 = ("JOHN ANTIOCO, LINKEDIN POST", "AS REPORTED BY NEXT TV, JUN 3, 2022")
assert " · ".join(SRC_TAKE1) == SRC_BOOKS and ", ".join(SRC_TAKE2) == SRC_ANTIOCO
TALKS_LATER = "EARLY 2007"                                             # [M] Antioco: serious merger talks only in early 2007
DOTCOM = "2000 · DOT-COM BUST"                                         # the old spec's line ("as the dot-com bubble burst")

# ==================================================================== film-only checks (stage 3, 20 Dec 2026: chapters 4-5)
# Arithmetic and on-screen forms of the figures above; no new data.
# ---- ch4 A: 2000 -> 2004, two columns of cases (BB00_TOK 49.6 -> BB04_TOK 60.5): "Blockbuster still grew"
assert BB04_TOK > BB00_TOK and BB_STORES[2004] > BB_STORES[2000]
COUNTRIES_S = f"US, ITS TERRITORIES + {COUNTRIES} MORE COUNTRIES"               # [B04] (rule 5: not "24 other countries", spoken)
assert round(BB_EMPLOYEES_2004, -3) == 84_000                          # "around eighty-four thousand" (on screen 84,300)
COL_ROW = 6                                                            # cases a row in the two columns
assert -(-BB04_TOK // COL_ROW) == 11 and -(-BB00_TOK // COL_ROW) == 9      # rows (ceil)
# ---- ch4 B-E: the timeline that runs along reel 4 (positions in years on one ruler; the dates are DATES_04)
RAIL_SPAN = (2004 + 4 / 12, 2007 + 5 / 12)                             # MAY 2004 .. JUN 2007 (the ruler's ends)
RAIL_AT = dict(online=2004 + 7.5 / 12, nofee=2005.0, total=2006 + 10 / 12, yearend06=2007.0, watch=2007 + 15 / 365)
assert DATES_04["online"] == "AUG 2004" and DATES_04["nofee"] == "JAN 1, 2005" and DATES_04["total"] == "NOV 1, 2006"
assert DATES_04["watch"] == "JAN 16, 2007" and all(RAIL_SPAN[0] < v < RAIL_SPAN[1] for v in RAIL_AT.values())
YEAREND06 = "YEAR-END 2006"                                            # [B06] "at end of 2006" (rule 5: not "end of 2006")
# ---- ch4 B: the late fees given up (FEES05_TOK = 4 .. 4.5 cases), its own estimate
FEES05_NOTE = "LATE FEES, 2005  ·  ITS OWN ESTIMATE"
assert FEES05_TOK[1] - FEES05_TOK[0] == 0.5                            # the range: half a case
# ---- ch4 D: the subscriber race at year-end 2006 (bars on one scale)
SUBS_SCALE = 7e6                                                       # the race track's length
assert BB_ONLINE_SUBS_2006 < NF_SUBS[2006] < SUBS_SCALE
# ---- ch4 E: titles as film frames, ONE FRAME = 1,000 TITLES
TITLE_UNIT = 1_000
STREAM_FRAMES, DVD_FRAMES = STREAM_TITLES // TITLE_UNIT, DVD_TITLES // TITLE_UNIT     # 1 vs 70
assert (STREAM_FRAMES, DVD_FRAMES) == (1, 70) and (STREAM_S, DVD_S) == ("~1,000", "70,000+")
TITLE_UNIT_S = f"ONE FRAME = {TITLE_UNIT:,} TITLES"
FREE_EXTRA = "+$0 EXTRA"                                               # [N07] "at no additional cost" (rule 5: not "no extra cost")
# ---- ch5 B: revenue 2005-2009, one scale ($6B)
REV_SCALE = 6e9
assert max(BB_REV_0509.values()) < REV_SCALE and sorted(BB_REV_0509) == sorted(NF_REV_0509) == list(range(2005, 2010))
assert all(NF_REV_0509[y] < NF_REV_0509[y + 1] for y in range(2005, 2009))          # Netflix grew every year
assert BB_REV_0509[2009] < BB_REV_0509[2005]                                         # Blockbuster slid
# ---- ch5 C: 2009 in tokens (a loss is cerise and hatched)
LOSS09_TOK = round(tokens(BB_NET_LOSS_2009), 1)                        # 5.6 cases lost
PROFIT09_TOK = round(tokens(NF_NET_INC_2009), 1)                       # 1.2 discs of profit
assert (LOSS09_TOK, PROFIT09_TOK) == (5.6, 1.2)
# ---- ch5 D: the stores as lights, ONE LIGHT = 100 STORES (year-end counts, [B04] [B06] [B09])
LIGHT = 100
LIGHTS = {y: round(BB_STORES[y] / LIGHT) for y in (2004, 2006, 2007, 2008, 2009)}    # 91 84 78 74 65
assert LIGHTS[2004] == 91 and LIGHTS[2009] == 65 and LIGHTS[2004] == 13 * 7
assert all(LIGHTS[a] > LIGHTS[b] for a, b in ((2004, 2006), (2006, 2007), (2007, 2008), (2008, 2009)))
LIGHT_UNIT = f"ONE LIGHT = {LIGHT} STORES"
YEAREND09 = "YEAR-END 2009"                                            # [B09] stores at end of 2009 ("by the start of 2010")
# ---- ch5 E / F: the fall
assert DISH_S == "$320M" and abs(DISH_TOK - 3.2) < 1e-9 and (CLOSED_ALL, LAST_STORE) == (2014, 2019)
NFMEM10_NOTE = "MEMBERS, BY ITS OWN COUNT"                             # [CH] "Netflix, which claims more than 15 million members"
# ---- sources on screen (chapters 4-5)
SRC_B06 = "BLOCKBUSTER 10-K FOR 2006"
SRC_N09 = "NETFLIX 10-K FOR 2009"
SRC_N07 = "NETFLIX PRESS RELEASE, JAN 16, 2007"
SRC_HBR = "JOHN ANTIOCO, HARVARD BUSINESS REVIEW, APRIL 2011"
SRC_KEY = "BLOCKBUSTER PRESS RELEASE, JUL 2, 2007"
SRC_B07 = "BLOCKBUSTER 10-K FOR 2007"
SRC_B09 = "BLOCKBUSTER 10-K FOR 2009 (FILED MAR 16, 2010)"
SRC_CH = "AFP, SEPT 23, 2010"
SRC_D = "AFP, APR 6, 2011"

# ==================================================================== film-only checks (stage 4, 20 Dec 2026: chapter 6, finale)
# Arithmetic and on-screen forms of the figures above; no new data.
# ---- ch6 A: the last DVDs (Sept 29, 2023), 25 years after the 1998 website
DVD_SPAN = f"{SITE_LAUNCH[-4:]}–{DVD_LAST[-4:]}"                      # "1998–2023"
DVD_YEARS = int(DVD_LAST[-4:]) - int(SITE_LAUNCH[-4:])                 # 25 ("after twenty-five years")
assert DVD_SPAN == "1998–2023" and DVD_YEARS == 25
SRC_DVD = "NPR, APR 18, 2023  ·  CBS NEWS"                             # [DVD]
STREAM_FROM = DATES_04["watch"]                                        # "JAN 16, 2007" (Watch Now, [N07])
MEMBERS_NOTE = "PAID MEMBERSHIPS  ·  YEAR-END 2025"                    # [N25] "crossed 325M" (rule 5: not "end of 2025")
# ---- ch6 B: one quarter (Jul-Sep 2026) as discs: the revenue pile, used up line by line, the operating profit left
Q3_PERIOD = "JUL–SEPT 2026"
SRC_N26 = "NETFLIX Q3 2026 SHAREHOLDER LETTER (OCT 20, 2026)"
Q3_PILE = round(tokens(Q3["rev"]), 1)                                  # 128.7 discs = $12.87B
_cum, Q3_CUTS = 0.0, []                                                # the pile used up in the letter's order (cumulative)
for _k in ("cor", "sm", "td", "ga"):
    _cum += Q3[_k]
    Q3_CUTS.append(round(tokens(_cum), 1))                             # 60.8, 69.2, 79.5, 84.2
Q3_OP_TOK = round(Q3_PILE - Q3_CUTS[-1], 1)                            # 44.5 discs left = operating profit
assert Q3_PILE == 128.7 and Q3_CUTS == [60.8, 69.2, 79.5, 84.2] and Q3_OP_TOK == 44.5
assert abs(Q3_OP_TOK - tokens(Q3["op"])) < 0.15                       # 44.5 vs 44.59 (cumulative rounding)
assert all(abs((b - a) - tokens(Q3[k])) < 0.1 for a, b, k in zip([0.0] + Q3_CUTS[:-1], Q3_CUTS, ("cor", "sm", "td", "ga")))
Q3_ROWS = [("−" + B(Q3[k], 1), lab) for k, lab in (("cor", "SHOWS + DELIVERY"), ("sm", "MARKETING"), ("td", "TECHNOLOGY"),
                                                     ("ga", "ADMIN"))]   # the old spec's waterfall labels (Q3_PARTS)
assert [r[0] for r in Q3_ROWS] == ["−$6.1B", "−$0.8B", "−$1.0B", "−$0.5B"] and [r[1] for r in Q3_ROWS] == [p[0] for p in Q3_PARTS[1:5]]
CENTS_S = f"≈ {round(q3_margin * 100)}¢ OF EACH $1"                    # "≈ 35¢ OF EACH $1" (rule 5: not "every dollar")
assert CENTS_S == "≈ 35¢ OF EACH $1" and abs(Q3_OP_TOK / Q3_PILE - NF_MARGIN_Q3_26) < 0.002   # the cerise part is 34.6% of the pile
assert Q3_PILE / BB04_TOK > 2 and X_Q3 == "2.1×"                       # 128.7 discs vs 60.5 cases: "more than twice"
# ---- ch6 D: lesson 2, the 16.1% (ch2 B's quarter) and how long Blockbuster kept its late fees
assert SUB_LAUNCH == "SEPT 1999" and DATES_04["nofee"] == "JAN 1, 2005"     # Netflix: no late fees [S1]; Blockbuster drops them [B04]
# ---- ch6 E: lesson 3, subscribers 2000 -> 2009 on one scale; streaming's first titles (ch4 E's frames)
assert 2009 - 2000 == 9 and (SUBS00, SUBS09, X_SUBS) == ("292K", "12.3M", "42×")   # "nine years later", "about forty times"
# ---- the finale: $50M against 2025 revenue per hour
HOURS_YEAR = 365 * 24
FINALE_MATH = f"{NF25_S} ÷ {HOURS_YEAR:,} HOURS"                       # "$45.2B ÷ 8,760 HOURS"
assert FINALE_MATH == "$45.2B ÷ 8,760 HOURS" and PER_HOUR_S == "≈ $5.2M AN HOUR" and HOURS_S == "9.7 HOURS"
assert abs(OFFER / (NF_REV_2025 / HOURS_YEAR) - 9.7) < 0.05 and hours_for_offer < 10    # "less than ten hours"
# the six editor's notes re-set big in the finale (two rows each; the accent row in cerise)
PAYOFF_BIG = {k: v for k, v in PAYOFF.items()}
