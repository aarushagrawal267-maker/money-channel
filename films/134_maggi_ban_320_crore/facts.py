"""134_maggi_ban_320_crore: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: on 5 June 2015 India's food regulator, the Food Safety and Standards Authority of India (FSSAI), ordered
Nestle India to withdraw and recall its Maggi instant noodles, calling them "unsafe and hazardous" after lab tests by
states found lead above the 2.5 ppm limit. Nestle said Maggi was "completely safe", but recalled and destroyed the
stock, which it valued at about Rs 320 crore (Rs 210 crore in the market + Rs 110 crore in factories and distribution
centres); the 27,420 tonnes it estimated were burned as fuel in the furnaces of cement plants (five at first). Maggi had
held 77% of India's instant-noodle market (Nielsen, Jan 2015). On 13 Aug 2015 the Bombay High Court set the ban aside,
calling it "arbitrary", and ordered fresh tests at three accredited labs (Jaipur, Mohali, Hyderabad); Nestle said on
16 Oct 2015 that all 90 samples were cleared. Maggi was relaunched on 9 Nov 2015 and had 42% of the market in Jan 2016
and 51% by March 2016 (Nielsen). Lesson: trust and habit are a brand's real balance sheet.

Every number shown or spoken is a constant here with its source (name, URL, publication date); anything computed is
asserted. The *_TXT strings are exactly what goes on screen, pinned to the constants. Importing this module re-runs
every check (quietly; run it as a script to print the figures).

Access note (26 Dec 2026): business-standard.com, nestle.in, deccanherald.com, moneylife.in and qz.com answer 403 to
this machine (WebFetch). Their pages were confirmed through web search (mode "standard", restricted to the domain),
which returned the articles' own text; each figure is ALSO confirmed on a page that opened directly (HTTP 200):
FoodNavigator, Swissinfo, Al Jazeera, Down To Earth, Legally India, Retail4Growth, siliconindia, domain-b, Reuters via
Yahoo Finance. Allegation rule: FSSAI and the court are named, Nestle's position (safe) is on screen, and 'lead' is not
in the title or the thumbnail.

The film's world is A KIRANA (CORNER SHOP) AT NIGHT AND THE KILN: a steel rolling shutter and a shelf of plain
turmeric-yellow noodle packs under a tube light (1 PACK = 1% OF THE MARKET), corrugated cartons of recalled stock
(1 CARTON = Rs 10 CRORE) and the glowing furnace of a cement plant. No Maggi or Nestle logo is drawn.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ---------------------------------------------------------------- the ban (FSSAI, 5 June 2015)
# Al Jazeera, "Indian Maggi instant noodles 'unsafe and hazardous'", published 5 Jun 2015 (opened directly):
# https://www.aljazeera.com/economy/2015/6/5/indian-maggi-instant-noodles-unsafe-and-hazardous
#   "Laboratory tests have found overwhelming evidence that Nestle India's instant noodle products are 'unsafe and
#   hazardous'" ... "the FSSAI issued a series of orders to Nestle, including withdrawing nine versions of its Maggi
#   instant noodles" ... tests "showed the noodles contained lead at levels far higher than legally allowed".
#   Nestle's statement: "Maggi noodles are completely safe and have been trusted in India for over 30 years."
# Down To Earth, "Temporary relief for Nestle India after Bombay High Court sets aside Maggi ban", 14 Aug 2015 (opened):
# https://www.downtoearth.org.in/news/food/temporary-relief-for-nestle-india-after-bombay-high-court-sets-aside-maggi-ban-50720
#   Nestle challenged the "ban imposed by the Food Safety and Standards Authority of India (FSSAI) on June 5"; FSSAI
#   acted after labs found lead above "the permissible limit of 2.5 parts per million".
# FoodNavigator, Joseph James Whitworth, "Nestle India to destroy Maggi noodles worth $50m", 16 Jun 2015 (opened):
# https://www.foodnavigator.com/Article/2015/06/16/Nestle-estimates-cost-of-withdrawn-Maggi-stock/
#   "lead was found in excess of maximum permissible levels of 2.5ppm"; "Nestle India has insisted they are safe."
AJ_BAN_URL = "https://www.aljazeera.com/economy/2015/6/5/indian-maggi-instant-noodles-unsafe-and-hazardous"
AJ_BAN_PUB = date(2015, 6, 5)
DTE_URL = ("https://www.downtoearth.org.in/news/food/"
           "temporary-relief-for-nestle-india-after-bombay-high-court-sets-aside-maggi-ban-50720")
DTE_PUB = date(2015, 8, 14)
FN_URL = "https://www.foodnavigator.com/Article/2015/06/16/Nestle-estimates-cost-of-withdrawn-Maggi-stock/"
FN_PUB = date(2015, 6, 16)
BAN_DATE = date(2015, 6, 5)
LEAD_LIMIT_PPM = 2.5
FSSAI_WORDS = "unsafe and hazardous"              # FSSAI's words, as quoted by Al Jazeera (5 Jun 2015)
NESTLE_WORDS = "Maggi noodles are completely safe"  # Nestle's statement, as quoted by Al Jazeera (5 Jun 2015)

# ---------------------------------------------------------------- the stock destroyed (Nestle India, 15-16 Jun 2015)
# FoodNavigator (16 Jun 2015, opened, see above): "Nestle India is destroying Maggi noodles worth an estimated Rs 320
#   crore (US$50m, EUR45m)"; the estimated sales value of the stock in the market "is around INR 210 Crores"; "there
#   were Maggi noodles and related materials in factories and distribution centres" ... "around INR 110 Crores".
# Business Standard (Capital Market), "Nestle India slips as Maggi worth Rs 320 crore being destroyed", 16 Jun 2015
# (403 here; text via business-standard.com-restricted web search): estimated sales value of the stock in the market,
# including trade partners, Rs 210 crore; stock in factories and distribution centres Rs 110 crore; broad estimates:
# https://www.business-standard.com/amp/article/news-cm/nestle-india-slips-as-maggi-worth-rs-320-crore-being-destroyed-115061600183_1.html
BS_320_URL = ("https://www.business-standard.com/amp/article/news-cm/"
              "nestle-india-slips-as-maggi-worth-rs-320-crore-being-destroyed-115061600183_1.html")
BS_320_PUB = date(2015, 6, 16)
STOCK_MARKET_CR = 210            # Rs crore, in the market (with trade partners)
STOCK_FACTORY_CR = 110           # Rs crore, in factories and distribution centres
STOCK_CR = 320                   # Rs crore, "about", Nestle's broad estimate
assert STOCK_MARKET_CR + STOCK_FACTORY_CR == STOCK_CR == 320
CRORE = 10_000_000
assert STOCK_CR * CRORE == 3_200_000_000                     # Rs 3.2 billion ("Rs 320 crore")

# ---------------------------------------------------------------- burned in cement plants (Jun 2015)
# Swissinfo, "Nestle noodle recall in India a logistical nightmare", 16 Jun 2015 (opened directly):
# https://www.swissinfo.ch/eng/business/nestl%c3%a9-noodle-recall-in-india-a-logistical-nightmare/41493756
#   "Nestle has obtained permission to burn the banned noodles in the incinerators of cement factories."; "The current
#   capacity is 700 tonnes a day across the five incineration facilities, meaning that it will take at least 40 days to
#   destroy 27,420 tonnes".
# Business Standard, "Recalled Maggi noodles to feed cement plants' furnaces", 16 Jun 2015 (403 here; text via search):
# https://www.business-standard.com/article/companies/maggi-heads-to-cement-plants-115061600034_1.html
#   "About 27,420 tonnes of Maggi noodles, under recall process, will end up in furnaces of cement plants across the
#   country - a mode that Nestle India has chosen to destroy the stock. The company has already tied up with five cement
#   manufacturing units". (Later reports: about 30,000 tonnes, 11 plants: not used.)
SWI_URL = "https://www.swissinfo.ch/eng/business/nestl%c3%a9-noodle-recall-in-india-a-logistical-nightmare/41493756"
SWI_PUB = date(2015, 6, 16)
BS_CEMENT_URL = "https://www.business-standard.com/article/companies/maggi-heads-to-cement-plants-115061600034_1.html"
BS_CEMENT_PUB = date(2015, 6, 16)
RECALL_TONNES = 27_420
CEMENT_PLANTS = 5
TONNES_PER_DAY = 700
assert RECALL_TONNES / TONNES_PER_DAY >= 39 and round(RECALL_TONNES / TONNES_PER_DAY) == 39   # "at least 40 days"

# ---------------------------------------------------------------- market share (Nielsen)
# Business Standard, "Post-ban, Maggi noodles still No.1 despite ceding large market share", 22 Feb 2016 (403 here;
# text via business-standard.com-restricted web search): Nielsen: Maggi's share of the instant noodles market fell to
# 42% in January 2016, "down from 77% in January 2015"; ITC's Yippee 33%:
# https://business-standard.com/article/companies/post-ban-maggi-noodles-still-no-1-despite-ceding-large-market-share-116022200412_1.html
# Cross-check (opened): siliconindia, "Maggi Tops Noodles Charts Amidst all Controversies", 18 Apr 2016: share "over 48
#   percent in February but still lower compared to the 77 percent" a year earlier (Nielsen).
# Business Standard, "Maggi back with a vengeance", 20 Apr 2016 (403 here; text via search): "by March 2016, it
#   recaptured 51 per cent of the market"; gained share every month since the November re-launch, as per Nielsen data:
# https://www.business-standard.com/amp/article/companies/maggi-back-with-a-vengeance-116042000031_1.html
# Retail4Growth, "Maggi back with a vengeance", 20 Apr 2016 (opened): "by March 2016, it recaptured 51 per cent of the
#   market"; "Since its re-launch in November last year, Maggi noodles have gained market share every month, as per
#   Nielsen data"; "more than 50 per cent market share, first time since May 2015".
#   https://retail4growth.com/news/maggi-back-with-a-vengeance-1957
# Nestle India release (19 Apr 2016, via domain-b, opened): "more than 50 per cent market share".
BS_SHARE_URL = ("https://business-standard.com/article/companies/"
                "post-ban-maggi-noodles-still-no-1-despite-ceding-large-market-share-116022200412_1.html")
BS_SHARE_PUB = date(2016, 2, 22)
BS_BACK_URL = "https://www.business-standard.com/amp/article/companies/maggi-back-with-a-vengeance-116042000031_1.html"
BS_BACK_PUB = date(2016, 4, 20)
R4G_URL = "https://retail4growth.com/news/maggi-back-with-a-vengeance-1957"
SHARE_JAN15 = 77                 # % of India's instant-noodle market, Nielsen, Jan 2015
SHARE_JAN16 = 42                 # %, Nielsen, Jan 2016
SHARE_MAR16 = 51                 # %, Nielsen, Mar 2016
assert SHARE_MAR16 > 50                                      # "half the market" (more than half)
assert SHARE_JAN15 > SHARE_MAR16 > SHARE_JAN16

# ---------------------------------------------------------------- the court (Bombay High Court, 13 Aug 2015)
# Al Jazeera, "India court lifts government ban on Maggi noodles", 13 Aug 2015 (opened):
# https://www.aljazeera.com/amp/economy/2015/8/13/india-court-lifts-government-ban-on-maggi-noodles
#   The court called the ban "arbitrary" and said it violated the "principles of natural justice"; "We direct that
#   Nestle send five samples from each batch of Maggi for testing to three labs." Nestle "has always maintained the
#   product is safe to eat".
# Legally India, "Bombay HC rules for Maggi: FSSAI acted arbitrarily", 13 Aug 2015 (opened): FSSAI "had acted in an
#   'arbitrary' manner when it banned the Maggi noodles"; fresh tests "by three separate laboratories ... private labs in
#   Punjab, Jaipur and Hyderabad which are recognized by the National Accreditation Board for Testing & Calibration
#   Laboratories". https://www.legallyindia.com/the-bench-and-the-bar/bombay-hc-rules-for-maggi-fssai-acted-arbitrarily-20150813-6432
# Down To Earth (14 Aug 2015, opened): the court "set the ban aside". Judgment: Writ Petition (L) No. 1688 of 2015,
#   Nestle India Ltd v. FSSAI & Ors, pronounced 13/8/2015 (V. M. Kanade and B. P. Colabawalla, JJ.).
# LiveLaw, "Bombay High Court quashes Maggi Ban order by FSSAI; orders Re-test", 13 Aug 2015 (opened): Division Bench of
#   Justices V. M. Kanade and B. P. Colabawalla; "the impugned orders are liable to be set aside" (natural justice not
#   followed); tests at "three Food Laboratories accredited and recognized by NABL".
#   https://livelaw.in/bombay-high-court-quashes-maggi-ban-order-by-fssai-orders-re-test-read-jt
LIVELAW_URL = "https://livelaw.in/bombay-high-court-quashes-maggi-ban-order-by-fssai-orders-re-test-read-jt"
COURT_WORDS = "the impugned orders are liable to be set aside"
AJ_COURT_URL = "https://www.aljazeera.com/amp/economy/2015/8/13/india-court-lifts-government-ban-on-maggi-noodles"
AJ_COURT_PUB = date(2015, 8, 13)
LI_URL = "https://www.legallyindia.com/the-bench-and-the-bar/bombay-hc-rules-for-maggi-fssai-acted-arbitrarily-20150813-6432"
COURT_DATE = date(2015, 8, 13)
COURT_WORD = "arbitrary"
LABS = 3
LAB_CITIES = ("JAIPUR", "MOHALI", "HYDERABAD")      # Swissinfo (4 Nov 2015): "based in Jaipur, Mohali and Hyderabad"
assert len(LAB_CITIES) == LABS

# ---------------------------------------------------------------- cleared, relaunched
# Reuters via Yahoo Finance, "Nestle's India unit says new tests find Maggi noodles safe", 16 Oct 2015 (opened):
# https://sg.finance.yahoo.com/news/nestles-india-unit-tests-maggi-noodle-safe-084602907--sector.html
#   results from "all three of the laboratories, mandated by the Bombay High Court"; all 90 samples, covering six
#   varieties, safe; lead "well below permissible limits".
# Swissinfo, "Nestle's noodles cleared by Indian labs", 4 Nov 2015 (opened):
# https://www.swissinfo.ch/eng/business/maggi-lead-contamination_nestl%c3%a9-s-noodles-cleared-by-indian-labs/41758320
#   "all the 90 samples, covering 6 variants"; three NABL-accredited labs "based in Jaipur, Mohali and Hyderabad";
#   "a ban lasting five months".
# domain-b, "Maggi regains over 50% noodle market share, launches new variants", 19 Apr 2016 (opened): "Nestle had
#   re-launched Maggi on 9 November". Nestle India press release "Welcome back MAGGI Noodles" (9 Nov 2015, via search).
REUTERS_URL = "https://sg.finance.yahoo.com/news/nestles-india-unit-tests-maggi-noodle-safe-084602907--sector.html"
CLEARED_PUB = date(2015, 10, 16)
SWI2_URL = "https://www.swissinfo.ch/eng/business/maggi-lead-contamination_nestl%c3%a9-s-noodles-cleared-by-indian-labs/41758320"
DOMAINB_URL = "https://domain-b.com/companies/companies_n/Nestle_India/20160419_noodle.html"
SAMPLES = 90
RELAUNCH = date(2015, 11, 9)
OFF_DAYS = (RELAUNCH - BAN_DATE).days
assert OFF_DAYS == 157 and 5 <= OFF_DAYS / 30.44 < 5.5                      # "five months" off the shelves
assert (2016 - 2015) * 12 + (3 - 6) == 9 < 12                                 # Jun 2015 -> Mar 2016: within a year
assert BAN_DATE < COURT_DATE < CLEARED_PUB < RELAUNCH

# ---------------------------------------------------------------- true scale on screen
PACKS = 100                                       # the shelf: 1 pack = 1% of the instant-noodle market
PACK_ROW = 10
assert PACKS == PACK_ROW * PACK_ROW
CARTON_CR = 10                                    # 1 carton = Rs 10 crore of stock
CARTONS_MARKET = STOCK_MARKET_CR // CARTON_CR     # 21
CARTONS_FACTORY = STOCK_FACTORY_CR // CARTON_CR   # 11
assert CARTONS_MARKET * CARTON_CR == STOCK_MARKET_CR and CARTONS_FACTORY * CARTON_CR == STOCK_FACTORY_CR
assert (CARTONS_MARKET, CARTONS_FACTORY) == (21, 11) and CARTONS_MARKET + CARTONS_FACTORY == 32

# ---------------------------------------------------------------- spoken forms (same constants)
assert STOCK_CR == 320                 # lines 1, 7: "three hundred twenty crore rupees"
assert SHARE_JAN15 == 77               # line 3: "seventy-seven percent"
assert BAN_DATE.year == 2015           # line 4: "In June twenty fifteen"
assert LABS == 3                       # line 10: "three labs"
assert (SHARE_JAN16, SHARE_MAR16) == (42, 51)   # line 12: "forty-two percent ... fifty-one"


def inr(n):
    """Indian digit grouping: 27420 -> '27,420', 3200000000 -> '3,20,00,00,000'."""
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


assert inr(27420) == "27,420" and inr(3_200_000_000) == "3,20,00,00,000" and inr(320) == "320"


def dmy(d):
    """'5 JUN 2015' (day month year, as an Indian date reads)."""
    return f"{d.day} {d.strftime('%b').upper()} {d.year}"


# ---------------------------------------------------------------- what the film puts on screen
RUPEE = "\u20b9"
STOCK_TXT = f"{RUPEE}{STOCK_CR} CRORE"                                   # "₹320 CRORE"
STOCK_SUB_TXT = "OF MAGGI NOODLES, BURNED"
STOCK_DATE_TXT = f"NESTL\u00c9 INDIA'S ESTIMATE, JUN {BS_320_PUB.year}"   # "NESTLÉ INDIA'S ESTIMATE, JUN 2015"
MARKET_TXT = f"{RUPEE}{STOCK_MARKET_CR} CR"                              # "₹210 CR"
FACTORY_TXT = f"{RUPEE}{STOCK_FACTORY_CR} CR"                            # "₹110 CR"
CARTON_KEY_TXT = f"1 CARTON = {RUPEE}{CARTON_CR} CRORE OF STOCK"
SHARE77_TXT = f"{SHARE_JAN15}%"
SHARE42_TXT = f"{SHARE_JAN16}%"
SHARE51_TXT = f"{SHARE_MAR16}%"
PACK_KEY_TXT = "1 PACK = 1% OF THE MARKET"                                # India's instant-noodle market (Nielsen)
NIELSEN15_TXT = "NIELSEN, JAN 2015"
NIELSEN_J16_TXT = "JAN 2016"
NIELSEN_M16_TXT = "MAR 2016"
BAN_DATE_TXT = dmy(BAN_DATE)                                             # "5 JUN 2015"
LEAD_TXT = f"LEAD ABOVE THE {LEAD_LIMIT_PPM} PPM LIMIT"                   # "LEAD ABOVE THE 2.5 PPM LIMIT"
TONNES_TXT = f"{inr(RECALL_TONNES)} TONNES"                              # "27,420 TONNES"
PLANTS_TXT = f"{CEMENT_PLANTS} CEMENT PLANTS"                            # "5 CEMENT PLANTS"
PLAN_DATE_TXT = f"NESTL\u00c9'S PLAN, JUN {SWI_PUB.year}"                  # "NESTLÉ'S PLAN, JUN 2015"
COURT_DATE_TXT = dmy(COURT_DATE)                                         # "13 AUG 2015"
LABS_TXT = f"FRESH TESTS AT {LABS} LABS"
SAMPLES_TXT = f"ALL {SAMPLES} SAMPLES CLEARED"
CLEARED_DATE_TXT = f"NESTL\u00c9, {dmy(CLEARED_PUB)}"                     # "NESTLÉ, 16 OCT 2015"
RELAUNCH_TXT = f"RELAUNCHED {dmy(RELAUNCH)}"                             # "RELAUNCHED 9 NOV 2015"
SOURCES_TXT = "Sources: Business Standard, FoodNavigator, Al Jazeera, Swissinfo (2015-16) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert STOCK_TXT == "\u20b9320 CRORE" and (MARKET_TXT, FACTORY_TXT) == ("\u20b9210 CR", "\u20b9110 CR")
assert (SHARE77_TXT, SHARE42_TXT, SHARE51_TXT) == ("77%", "42%", "51%")
assert BAN_DATE_TXT == "5 JUN 2015" and COURT_DATE_TXT == "13 AUG 2015" and RELAUNCH_TXT == "RELAUNCHED 9 NOV 2015"
assert LEAD_TXT == "LEAD ABOVE THE 2.5 PPM LIMIT" and TONNES_TXT == "27,420 TONNES" and PLANTS_TXT == "5 CEMENT PLANTS"
assert CLEARED_DATE_TXT == "NESTL\u00c9, 16 OCT 2015" and SAMPLES_TXT == "ALL 90 SAMPLES CLEARED"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_"):
            print(f"{k:20s} {v}")
