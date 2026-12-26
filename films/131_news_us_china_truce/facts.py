"""131_news_us_china_truce: every figure the film may say or show (NEWS: new research, week of 19-26 Dec 2026).

THE STORY: on Wed 23 Dec 2026 the US Treasury Secretary and the US Trade Representative announced that the US and
China agreed to extend their trade truce (the "Busan Agreement") by six months, to July 10, 2027; China's Ministry of
Commerce confirmed it on Thu 24 Dec. The truce keeps tariffs low and eases China's export limits on rare earths.

Every number shown or spoken is a constant here with its source (name, URL, publication date); anything computed is
asserted. The *_TXT strings are exactly what goes on screen, pinned to the constants, so a typo cannot reach the
picture. Importing this module re-runs every check (quietly; run it as a script to print the figures).

The film's world is THE NIGHT CONTAINER TERMINAL seen from straight above: wet asphalt under sodium floodlights,
painted quay lettering, container roofs, a yard block of 181 containers laid out as a calendar (one box = one day).
"""
from datetime import date, timedelta

# ---------------------------------------------------------------- sourced facts
# PRIMARY: joint statement of US Treasury Secretary Scott Bessent and US Trade Representative Jamieson Greer, posted
# on X on Wed Dec 23, 2026: "today, the U.S. and China have agreed to a six-month extension of the Busan Agreement to
# July 10, 2027. This avoids unnecessary disruption to the economy, while we intensify our efforts to restore
# critical industries." (The X post itself answered HTTP 402 to this machine; its text as quoted by AP and AFP, and
# reproduced in full by Breitbart, Dec 23, 2026:
# https://www.breitbart.com/economy/2026/12/23/scott-bessent-jameison-greer-announce-six-month-extension-of-china-trade-truce/ )
# Newsquawk headline, Dec 23, 2026 20:52 UTC: "US Treasury Secretary Bessent says US and China have agreed to a
# six-month extension of the Busan Agreement to July 10th 2027":
# https://www.newsquawk.com/headlines/us-treasury-secretary-bessent-says-us-and-china-have-agreed-to-a-six-month-extension-of-the-busan-agreement-to-july-10th-2027
EXTENSION_MONTHS = 6
NEW_END = date(2027, 7, 10)
ANNOUNCED = date(2026, 12, 23)
QUOTE = "avoids unnecessary disruption to the economy"          # the statement's own words (line 7)

# AP, "Trump administration says the US and China have agreed to extend their trade truce for 6 months",
# Dec 23, 2026 5:09 pm EST, updated Dec 24, 2026 7:44 am EST:
# https://www.bnnbloomberg.ca/business/international/2026/12/23/trump-administration-says-the-us-and-china-have-agreed-to-extend-their-trade-truce-for-6-months/
# (also https://abcnews.com/US/wireStory/trump-administration-us-china-agreed-extend-trade-truce-139154848 ):
# "extend their trade truce by six months" ... "until July 10, 2027"; "It was originally set to expire Jan. 10" (after
# an earlier extension); agreed by Trump and Xi in Busan, South Korea, in late 2025; both sides agreed "to keep tariff
# rates low and ease export restrictions, including on China's rare earth elements", used in products "ranging from
# electric vehicles to fighter jets and missiles"; China's Ministry of Commerce confirmed the six-month extension early
# Thursday (Dec 24); Trump started a trade war with China in early 2025, "pushing tariffs on Chinese imports as high as
# 145%"; Congress passed a bill to further restrict China's access to high-powered chips (not yet signed) and "Beijing
# has warned of possible countermeasures that could upset the truce".
OLD_END = date(2027, 1, 10)
CHINA_CONFIRMED = date(2026, 12, 24)
BUSAN_YEAR = 2025
PEAK_TARIFF_2025 = 145                                            # percent, "as high as 145%"
PEAK_YEAR = 2025                                                  # "in early 2025" ... "as high as 145%"
AP_DATE = date(2026, 12, 23)

# AFP via The Korea Times, "US says China trade truce extended until July 10", Dec 24, 2026:
# https://www.koreatimes.co.kr/world/20261224/us-says-china-trade-truce-extended-until-july-10
# "agreed to extend their trade truce by six months, freezing tariff levels through July 10" (lines 3, 9).
AFP_DATE = date(2026, 12, 24)

# NPR (via OPB), "Congress just made it harder to sell Nvidia chips to China. Here's what's in the bill",
# Dec 21-22, 2026: https://www.opb.org/article/2026/12/22/heres-whats-in-the-new-bill-limiting-nvidia-chip-sales-to-china/
# "The House approved it 331-0 on Dec. 21, a day after the Senate passed it by unanimous consent"; it tightens controls
# on exports of advanced AI chips to China; it awaits the President's signature.
HOUSE_YES, HOUSE_NO = 331, 0
HOUSE_DATE = date(2026, 12, 21)

# Council on Foreign Relations, Benn Steil, "Who Pays Trump's Tariffs?", Nov 4, 2025:
# https://www.cfr.org/articles/who-pays-trumps-tariffs  "U.S. Customs and Border Protection bills the U.S. importer
# directly" ... "The cost can also be passed on to U.S. consumers ... in the form of higher prices" (an estimated 55%
# passed on by October 2025). Line 8 says "they often show up in prices" and shows no number from it.
CFR_DATE = date(2025, 11, 4)

# ---------------------------------------------------------------- computed (asserted)
DAYS_ADDED = (NEW_END - OLD_END).days                             # "one hundred eighty-one more days"
assert DAYS_ADDED == 181
assert (NEW_END.year - OLD_END.year) * 12 + NEW_END.month - OLD_END.month == EXTENSION_MONTHS   # "six months"
assert NEW_END.day == OLD_END.day == 10                           # Jan 10 -> Jul 10
assert CHINA_CONFIRMED - ANNOUNCED == timedelta(days=1)           # "Beijing confirmed it the next day"
assert ANNOUNCED.weekday() == 2 and CHINA_CONFIRMED.weekday() == 3   # Wednesday, Thursday (as AP says)
assert date(2026, 12, 19) <= ANNOUNCED <= date(2026, 12, 26)      # this week's story
assert HOUSE_YES - HOUSE_NO == 331 and date(2026, 12, 19) <= HOUSE_DATE <= date(2026, 12, 26)

# The calendar yard: one container per added day, Mon Jan 11 ... Sat Jul 10, 2027, laid out in week rows (Mon-Sun).
DAYS = [OLD_END + timedelta(days=k) for k in range(1, DAYS_ADDED + 1)]
assert DAYS[0] == date(2027, 1, 11) and DAYS[-1] == NEW_END and len(DAYS) == 181
assert DAYS[0].weekday() == 0                                     # the first box is a Monday: rows start clean
WEEK_ROWS = (DAYS_ADDED + 6) // 7
assert WEEK_ROWS == 26 and DAYS_ADDED == 25 * 7 + 6               # 25 full weeks + Mon-Sat of the last
MONTH_DAYS = {}
for d in DAYS:
    MONTH_DAYS[d.month] = MONTH_DAYS.get(d.month, 0) + 1
assert MONTH_DAYS == {1: 21, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 10} and sum(MONTH_DAYS.values()) == 181

# The 2025 peak at true scale (an illustration on screen): on $100 of goods, a 145% tariff is $145.
GOODS_EXAMPLE = 100
TARIFF_EXAMPLE = GOODS_EXAMPLE * PEAK_TARIFF_2025 // 100
assert TARIFF_EXAMPLE == 145 and TARIFF_EXAMPLE / GOODS_EXAMPLE == 1.45

# ---------------------------------------------------------------- spoken forms (same constants)
assert EXTENSION_MONTHS == 6                     # line 1 "added six months"
assert OLD_END == date(2027, 1, 10)              # line 2 "due to end January tenth"
assert NEW_END == date(2027, 7, 10)              # line 3 "runs to July tenth"
assert DAYS_ADDED == 181                         # line 3 "one hundred eighty-one more days"
assert PEAK_YEAR == 2025 and PEAK_TARIFF_2025 == 145    # line 4 "in twenty twenty-five ... one hundred forty-five percent"
assert NEW_END.month == 7                        # line 9 "at least until July"


# ---------------------------------------------------------------- what the film puts on screen
def dtxt(d):
    return d.strftime("%b %d, %Y").upper().replace(" 0", " ")     # "JUL 10, 2027"


MONTHS_TXT = f"+{EXTENSION_MONTHS} MONTHS"                         # "+6 MONTHS"
NEW_END_TXT = dtxt(NEW_END)                                        # "JUL 10, 2027"
OLD_END_TXT = dtxt(OLD_END)                                        # "JAN 10, 2027"
ANN_TXT = dtxt(ANNOUNCED)                                          # "DEC 23, 2026"
CONF_TXT = dtxt(CHINA_CONFIRMED)                                   # "DEC 24, 2026"
DAYS_TXT = f"{DAYS_ADDED}"                                         # "181"
RANGE_TXT = f"{dtxt(DAYS[0])[:6]} \u2013 {NEW_END_TXT}"            # "JAN 11 – JUL 10, 2027"
PEAK_TXT = f"{PEAK_TARIFF_2025}%"                                  # "145%"
GOODS_TXT = f"${GOODS_EXAMPLE}"                                    # "$100"
TARIFF_TXT = f"${TARIFF_EXAMPLE}"                                  # "$145"
VOTE_TXT = f"{HOUSE_YES}\u2013{HOUSE_NO}"                          # "331–0"
HOUSE_TXT = dtxt(HOUSE_DATE)                                       # "DEC 21, 2026"
CFR_TXT = dtxt(CFR_DATE)                                           # "NOV 4, 2025"
QUOTE_TXT = f"\u201c\u2026{QUOTE}\u2026\u201d"
SOURCES_TXT = "Sources: US Treasury & USTR joint statement (Dec 23, 2026), AP, AFP \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert MONTHS_TXT == "+6 MONTHS" and NEW_END_TXT == "JUL 10, 2027" and OLD_END_TXT == "JAN 10, 2027"
assert ANN_TXT == "DEC 23, 2026" and CONF_TXT == "DEC 24, 2026" and HOUSE_TXT == "DEC 21, 2026"
assert DAYS_TXT == "181" and RANGE_TXT == "JAN 11 \u2013 JUL 10, 2027" and PEAK_TXT == "145%"
assert GOODS_TXT == "$100" and TARIFF_TXT == "$145" and VOTE_TXT == "331\u20130" and CFR_TXT == "NOV 4, 2025"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_") and k != "DAYS":
            print(f"{k:18s} {v}")
