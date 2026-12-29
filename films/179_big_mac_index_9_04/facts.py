"""179_big_mac_index_9_04: every figure the film may say or show (NEW topic, verified 29 Dec 2026).

THE STORY: Since 1986 The Economist has priced the Big Mac around the world to test whether exchange rates make
sense (the Big Mac index). In its latest edition (July 2026, 54 entries) a Big Mac cost $6.22 in the US, $9.04 in
Switzerland (CHF 7.30; 45% more than the US) and $2.38 in Indonesia (Rp 43,000; the cheapest of the 54, 62% less).
India's entry is the chicken Maharaja Mac: $2.45 (Rs 236.25). By the index, a cheap burger means a currency looks
undervalued; but wages and rents are lower there too, which keeps the burger cheap. $9.04 swapped into rupiah buys
almost four (3.8) Indonesian Big Macs. Lesson: an exchange rate isn't the whole story; the same money buys very
different amounts in different places.

SOURCES (opened and read 29 Dec 2026; copies saved in scratch 179/src/)
  1. The Economist, "big-mac-data" (the data behind The Economist's Big Mac index, its own GitHub repository, MIT
     licence), output-data/big-mac-raw-index.csv, the July 2026 edition (rows dated 2026-07-01, 54 rows):
     https://github.com/TheEconomist/big-mac-data  (raw file:
     https://raw.githubusercontent.com/TheEconomist/big-mac-data/master/output-data/big-mac-raw-index.csv,
     sha256 bca5579d...; downloaded 29 Dec 2026). Columns used: local_price, dollar_ex (local currency per dollar),
     dollar_price, USD (raw index vs the dollar). The README: prices "from McDonald's directly and from reporting
     around the world"; exchange rates from Refinitiv Datastream (July 2022 on).
       United States  USD 6.22                 -> $6.22
       Switzerland    CHF 7.30   / 0.80735     -> $9.0419  USD +0.45369  (most expensive of the 54)
       Indonesia      IDR 43,000 / 18,065      -> $2.3803  USD -0.61732  (cheapest of the 54)
       Taiwan         TWD 78     / 32.1875     -> $2.4233  (not on screen; description only)
       India          INR 236.25 / 96.26375    -> $2.4542  USD -0.60543
     The January 2027 edition is not out (29 Dec 2026): July 2026 is the latest. The Economist's web pages refuse
     this machine, so the edition's own article was not read; its publication date (Thursday 30 Jul 2026) comes
     from (3) / (5), which report it on 2 Aug 2026.
  2. DataHub mirror, "big-mac-index" (core dataset), last updated 9 Dec 2026, retrieved from The Economist's
     repository at commit 0d97104 ("July 2026 update"): https://datahub.io/core/big-mac-index  Same July 2026 rows
     (Switzerland 9.0419272929956, Indonesia 2.38029338499862, Taiwan 2.42330097087379, India 2.45419485528041;
     US "$6.22 in July 2026"): CONFIRMS (1).
  3. Calcalist (CTech), "Israel ranks second in The Economist's Big Mac Index", 2 Aug 2026:
     https://www.calcalistech.com/ctechnews/article/rj73az6rgx  "The Economist's Big Mac Index, which is
     celebrating its 40th anniversary" (published since 1986); Switzerland "$9.04", US "$6.22", Indonesia "$2.38",
     Taiwan "$2.42", India "$2.45": CONFIRMS (1) and the year 1986.
  4. CNBC Indonesia, "Pesan tersembunyi di balik harga Big Mac Indonesia termurah di dunia", 2 Aug 2026:
     https://www.cnbcindonesia.com/research/20260802095711-128-755781/pesan-tersembunyi-di-balik-harga-big-mac-indonesia-termurah-di-dunia
     the July 2026 update ("pembaruan Big Mac Index Juli 2026"): Indonesia "sekitar US$2,38", the cheapest;
     "Big Mac Index pertama kali diperkenalkan pada 1986"; burger prices "mencerminkan biaya tenaga kerja, sewa
     restoran, listrik, transportasi" (labour, restaurant rent, electricity, transport); for Indonesia "rendahnya
     upah, biaya sewa dan tingkat pendapatan turut menjelaskan perbedaan tersebut" (low wages, rents and incomes
     help explain the gap): the source of line 9.
  5. JNS, "Israel ranked second in Big Mac Index 2026", 2 Aug 2026 ("published on Thursday"):
     https://www.jns.org/news/israel-news/israel-ranked-second-in-big-mac-index-2026  Israel "$7.67", US "$6.22",
     Taiwan "$2.42".
  6. The Week, "What does the Big Mac Index really measure?", last updated 11 Jan 2015:
     https://theweek.com/articles/451922/what-does-big-mac-index-really-measure  India: "their Big Mac (the
     Maharaja Mac) is made out of chicken, not beef"; the index "was started as a joke in 1986".
     (Wikipedia, 'Big Mac Index', citing The Economist: introduced "in September 1986 by Pam Woodall"; not shown.)

  Leads checked:
   - July 2026: US $6.22, Switzerland $9.04, Indonesia $2.38 (datahub mirror): CONFIRMED in The Economist's own data
     (1) and the mirror (2). Indonesia, not Taiwan, is the cheapest ($2.3803 < $2.4233): the hook says Indonesia.
   - Israel second most expensive at $7.67; Taiwan $2.42 (JNS): $7.67 and $2.42 CONFIRMED (1), but Israel is 5th of
     54 in The Economist's table (Uruguay $8.94, Norway $8.05, Colombia $8.00 are higher): DROPPED (not needed).
   - India (Maharaja Mac) about $2.62 (World Population Review, SECOND-HAND): that page's table is labelled 2025
     ('Last Updated: October 10, 2024'). REPLACED by The Economist's July 2026 figure, $2.45 (1), (3).
   - 'Since 1986': The Economist's own page refuses this machine; CONFIRMED by (3), (4) and (6).
   - 'India uses the chicken Maharaja Mac': (6); The Economist's India price (Rs 236.25) is that burger's.
"""
from fractions import Fraction as Fr

# ------------------------------------------------------------------ sources
ECON_NAME = "The Economist, Big Mac index data (big-mac-data on GitHub), July 2026 edition"
ECON_URL = "https://github.com/TheEconomist/big-mac-data"
ECON_PUB = "Jul 2026"
DH_NAME = "DataHub, big-mac-index (mirror of The Economist's data, 'July 2026 update')"
DH_URL = "https://datahub.io/core/big-mac-index"
DH_PUB = "updated Dec 9, 2026"
CAL_NAME = "Calcalist (CTech), 'Israel ranks second in The Economist's Big Mac Index'"
CAL_URL = "https://www.calcalistech.com/ctechnews/article/rj73az6rgx"
CAL_PUB = "Aug 2, 2026"
CNBC_NAME = "CNBC Indonesia, 'Pesan tersembunyi di balik harga Big Mac Indonesia termurah di dunia'"
CNBC_URL = ("https://www.cnbcindonesia.com/research/20260802095711-128-755781/"
            "pesan-tersembunyi-di-balik-harga-big-mac-indonesia-termurah-di-dunia")
CNBC_PUB = "Aug 2, 2026"
WEEK_NAME = "The Week, 'What does the Big Mac Index really measure?'"
WEEK_URL = "https://theweek.com/articles/451922/what-does-big-mac-index-really-measure"
WEEK_PUB = "updated Jan 11, 2015"
PHOTO_CREDIT = "Photo: pointnshoot / CC BY 2.0"          # assets/photos/mcdonalds_big_mac.jpg (Flickr 432984523)

# ------------------------------------------------------------------ (1) The Economist, July 2026 edition
YEAR0 = 1986                       # the index began in 1986 (3), (4), (6)
EDITION = "JUL 2026"               # rows dated 2026-07-01 (1)
N_ENTRIES = 54                     # rows in the July 2026 edition (1) (the euro area is one entry)
assert 2026 - YEAR0 == 40          # (3) "celebrating its 40th anniversary"

US_PRICE = Fr("6.22")              # USD 6.22 (1)
CH_LOCAL, CH_EX = Fr("7.30"), Fr("0.80735")          # CHF 7.30, CHF 0.80735 per $ (1)
ID_LOCAL, ID_EX = 43000, Fr("18065")                 # IDR 43,000, IDR 18,065 per $ (1)
IN_LOCAL, IN_EX = Fr("236.25"), Fr("96.26375")       # INR 236.25 (chicken Maharaja Mac), INR 96.26375 per $ (1)
TW_LOCAL, TW_EX = 78, Fr("32.1875")                  # TWD 78 (1); description only

CH = CH_LOCAL / CH_EX              # $9.0419...
ID = ID_LOCAL / ID_EX              # $2.3803...
IN = IN_LOCAL / IN_EX              # $2.4542...
TW = TW_LOCAL / TW_EX              # $2.4233...
assert f"{float(CH):.2f}" == "9.04" and abs(float(CH) - 9.0419272929956) < 1e-9       # dollar_price column (1)
assert f"{float(ID):.2f}" == "2.38" and abs(float(ID) - 2.38029338499862) < 1e-9
assert f"{float(IN):.2f}" == "2.45" and abs(float(IN) - 2.45419485528041) < 1e-9
assert f"{float(TW):.2f}" == "2.42" and abs(float(TW) - 2.42330097087379) < 1e-9
assert ID < TW < IN                # Indonesia the cheapest; Taiwan, then India next (1)

# the raw index vs the dollar: dollar price / US price - 1
CH_VS_US = CH / US_PRICE - 1       # +0.4537
ID_VS_US = ID / US_PRICE - 1       # -0.6173
IN_VS_US = IN / US_PRICE - 1       # -0.6054
assert abs(float(CH_VS_US) - 0.45369) < 5e-6 and abs(float(ID_VS_US) + 0.61732) < 5e-6   # the USD column (1)
assert abs(float(IN_VS_US) + 0.60543) < 5e-6
CH_PCT = round(float(CH_VS_US) * 100)                  # 45 ("45% more")
ID_PCT = round(-float(ID_VS_US) * 100)                 # 62 ("62% less")
assert (CH_PCT, ID_PCT) == (45, 62)

# $9.04 swapped into rupiah buys 3.8 Indonesian Big Macs
SWAP_IDR = CH * ID_EX              # Rp 163,342
N_MACS = CH * ID_EX / ID_LOCAL     # = CH / ID = 3.7987
assert N_MACS == CH / ID
assert round(float(N_MACS), 1) == 3.8 and round(float(Fr("9.04") / Fr("2.38")), 1) == 3.8   # shown: 3.8
assert 3.5 < N_MACS < 4            # "almost four Big Macs" (line 10)
assert round(float(SWAP_IDR), -2) == 163300

# the true-scale patties: 1 patty = $1
PATTY = 1
ROWS = [("SWITZERLAND", CH), ("US", US_PRICE), ("INDIA", IN), ("INDONESIA", ID)]
assert [round(float(v), 2) for _, v in ROWS] == [9.04, 6.22, 2.45, 2.38]
assert max(v for _, v in ROWS) == CH and min(v for _, v in ROWS) == ID


def usd(v):
    return f"${float(v):.2f}"


assert usd(CH) == "$9.04" and usd(ID) == "$2.38" and usd(US_PRICE) == "$6.22" and usd(IN) == "$2.45"

# ------------------------------------------------------------------ number formats
DOT = " \u00b7 "
MINUS = "\u2212"
ARROW = "\u2192"

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0; lines 1, 2, 13)
A_KICK = "THE BIG MAC INDEX" + DOT + EDITION
A_CH_NAME, A_CH = "SWITZERLAND", usd(CH)                # $9.04
A_ID_NAME, A_ID = "INDONESIA", usd(ID)                  # $2.38
A_SAME = "SAME BURGER."
A_Q = "WHY?"
A_SRC = f"IN US DOLLARS{DOT}THE ECONOMIST{DOT}{EDITION}"
A_PHOTO = PHOTO_CREDIT.upper()

# B  the index (line 3)
B_HEAD = "THE BIG MAC INDEX"
B_SINCE = f"THE ECONOMIST{DOT}SINCE {YEAR0}"
B_T1 = ["SWITZERLAND", "CHF 7.30", f"= {usd(CH)}"]
B_T2 = ["INDONESIA", "RP 43,000", f"= {usd(ID)}"]
B_EX = "LOCAL PRICE, AT THE MARKET EXCHANGE RATE"
B_NOTE = f"{N_ENTRIES} PLACES{DOT}{EDITION}"
assert B_T1[1] == f"CHF {float(CH_LOCAL):.2f}" and B_T2[1] == f"RP {ID_LOCAL:,}"

# C  the patty rows (lines 4-7): 1 patty = $1
C_HEAD = "ONE BIG MAC, IN US DOLLARS"
C_KEY = f"1 PATTY = ${PATTY}"
C_ROWS = [(n, usd(v)) for n, v in ROWS]
C_CH_PCT = f"+{CH_PCT}%"
C_ID_PCT = f"{MINUS}{ID_PCT}%"
C_ID_SUB = f"CHEAPEST OF {N_ENTRIES}"
C_IN_SUB = "MAHARAJA MAC: CHICKEN, NOT BEEF"
C_US_SUB = "THE BENCHMARK"
C_SRC = f"THE ECONOMIST BIG MAC INDEX{DOT}{EDITION}"
assert C_ROWS == [("SWITZERLAND", "$9.04"), ("US", "$6.22"), ("INDIA", "$2.45"), ("INDONESIA", "$2.38")]

# E  why (lines 8, 9)
E_HEAD = "CHEAP BURGER ="
E_HEAD2 = "CURRENCY LOOKS"
E_STAMP = "UNDERVALUED?"
E_LAYERS = ["RENT", "POWER", "WAGES", "TRANSPORT", "INGREDIENTS"]   # (4): rent, electricity, labour, transport
E_LOWER = "LOWER IN INDONESIA"
E_LOW = {"RENT", "WAGES"}                               # (4): low wages and rents (line 9)
E_SRC = f"CNBC INDONESIA{DOT}AUG 2026"

# F  the swap (line 10): true scale, 3.8 burgers
F_FROM = usd(CH)
F_FROM_SUB = "ONE SWISS BIG MAC"
F_N = f"{float(N_MACS):.1f}"                            # 3.8
F_N_SUB = "BIG MACS IN INDONESIA"
F_EACH = f"RP {ID_LOCAL:,} EACH"
F_SRC = f"AT JUL 2026 EXCHANGE RATES{DOT}THE ECONOMIST"
assert F_N == "3.8"

# G  the lesson (lines 11, 12)
G_RATE = f"$1 = RP {int(ID_EX):,}"                    # the market exchange rate in The Economist's July 2026 data (1)
G_RATE_SUB = f"MARKET EXCHANGE RATE{DOT}{EDITION}"
assert G_RATE == "$1 = RP 18,065"
G_T1 = "LOOK PAST THE RATE:"
G_T2 = "ASK WHAT IT BUYS"
G_T3 = "SAME MONEY,"
G_T4 = "DIFFERENT AMOUNTS"
G_NOTE = "NOT FINANCIAL ADVICE"

# the fixed lines (all film long)
SOURCES_TXT = f"SOURCES: THE ECONOMIST BIG MAC INDEX ({EDITION}){DOT}SEE DESCRIPTION"
DISCLAIMER_TXT = "FOR EDUCATION ONLY" + DOT + "NOT FINANCIAL ADVICE"
