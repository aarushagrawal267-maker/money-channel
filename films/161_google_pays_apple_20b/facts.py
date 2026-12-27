"""161_google_pays_apple_20b: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: Type a search into Safari on an iPhone and it goes to Google, because Google is Safari's default search
engine and pays Apple a share of the ad revenue those searches earn. The court in the US government's search case
(US District Court for the District of Columbia, Judge Amit P. Mehta) found that Google's 2022 payment to Apple was an
estimated $20 billion (worldwide queries): about $634 every second. Why pay so much? People rarely change a default:
in 2020 only 5.1% of searches on iPhones went to a rival search engine, and every search is a chance to show ads.
On 5 Aug 2024 the court ruled Google broke antitrust law (Sherman Act section 2) through its exclusive distribution
deals; Google is appealing (it says it "prevailed in the marketplace fair and square"). The final judgment of
5 Dec 2025 still lets Google pay Apple for the default, as long as the deal is not exclusive (Apple may promote
rivals) and ends after one year at most. Lesson: defaults are worth billions to whoever sets them, so check yours.

SOURCES (all opened 27 Dec 2026; PDFs kept in the scratch folder 161/src/):
  1. MEMORANDUM OPINION, United States v. Google LLC, No. 1:20-cv-03010 (APM), US District Court for the District of
     Columbia, ECF No. 1033, filed and dated 5 Aug 2024 (Amit P. Mehta, United States District Judge):
     https://storage.courtlistener.com/recap/gov.uscourts.dcd.223205/gov.uscourts.dcd.223205.1033.0.pdf
     FOF 299 (p. 107): "In 2022, Google's revenue share payment to Apple was an estimated $20 billion (worldwide
     queries)." FOF 298 (p. 107): "In return for these default placements, Google pays Apple [redacted] % of its ad
     revenue on Safari and Chrome" (the percentage is blacked out in the public opinion). p. 213: "Users are free to
     navigate to Google's rivals through non-default search access points, but they rarely do. In 2020 only 5.1% of
     all search queries on iOS devices went to a rival GSE through a non-default access point." (also FOF 296:
     "Only 5.1% of all searches on iPhones are conducted on a GSE other than Google"). Conclusion (p. 276): "Google
     has violated Section 2 of the Sherman Act by maintaining its monopoly in two product markets in the United
     States -- general search services and general text advertising -- through its exclusive distribution agreements."
  2. Bloomberg (Leah Nylen), "Google Payments to Apple Reached $20 Billion in 2022, Cue Says", via Yahoo Finance,
     updated 2 May 2024: https://au.finance.yahoo.com/news/google-payments-apple-reached-20-220947331.html
     ($20 billion in 2022 to be the default search engine in Safari; newly unsealed court documents) -- lead 1.
  3. 9to5Mac (Chance Miller), 5 Aug 2024:
     https://9to5mac.com/2024/08/05/googles-20b-default-search-deal-with-apple-violates-antitrust-law-judge-rules/
     Judge Amit Mehta ruled the default deals, Apple's included, violated antitrust law; Kent Walker (Google): "we
     plan to appeal." -- lead 2.
  4. FINAL JUDGMENT, United States v. Google LLC, No. 20-cv-3010 (APM), ECF No. 1462, filed and dated 5 Dec 2025:
     https://www.justice.gov/atr/media/1421546/dl
     IV.M: Google may not condition consideration for Apple setting Google as the default on one device on Apple
     doing so elsewhere; "Any agreement containing a default condition permitted by this provision must expire after
     one year and must expressly permit Apple to promote any Third-Party General Search Service and Third-Party GenAI
     Product." Payments are not banned. The judgment expires six years from its effective date.
     9to5Mac (Marcus Mendes), 2 Sep 2025 (the remedies ruling): "Google gets to keep paying Apple to be the default
     (albeit not exclusive) search engine on Safari"; "Google can't condition revenue share on keeping any Google
     service as the default for more than one year":
     https://9to5mac.com/2025/09/02/apples-deals-with-google-largely-unaffected-in-antitrust-case-ruling/
     (lead 3, AppleInsider 2 Sep 2025, answered 403 here; replaced by the judgment itself and 9to5Mac.)
  5. Google's appeal: MacRumors (Juli Clover), 22 May 2026, Google's brief to the US Court of Appeals for the D.C.
     Circuit: "Google just prevailed in the marketplace fair and square."
     https://www.macrumors.com/2026/05/22/google-search-monopoly-appeal/
     Brief for the United States, D.C. Cir. Nos. 26-5023, 26-5047, 26-5049, filed 21 Oct 2026, cover "ORAL ARGUMENT
     NOT YET SCHEDULED", quoting Google's brief ("fair and square," Br. 44): https://www.justice.gov/atr/media/1470911/dl
     No appeal decision found as of 27 Dec 2026 (the appeal is pending).
     The same brief is the plaintiffs' opening brief on cross-appeal: it asks for "a ban on Google's search-related
     payments to distributors (a payment ban)" (description only).
  Leads checked:
   - $20 billion in 2022 (Bloomberg via Yahoo, May 2024): CONFIRMED, and in the court's own opinion (1), which says
     "an estimated $20 billion (worldwide queries)": on screen "2022 · ESTIMATE · WORLDWIDE".
   - Judge Mehta (D.D.C.) ruled the default deals, Apple's included, violated antitrust law; Google to appeal: CONFIRMED.
   - Remedies: payments allowed if not exclusive, one-year agreements: CONFIRMED in the final judgment (4).
   - 36% of Safari search ad revenue (second-hand; Cult of Mac page does not even mention it): found only in the
     plaintiffs' proposed findings (ECF 839, Feb 2024) citing Google's expert; the court's opinion blacks the figure
     out. DROPPED: the film shows the court's own blacked-out sentence instead.

THE WORLD: THE EXCHANGE (make_board.py, scene.py): a telephone switchboard at night. A black Bakelite jack panel in a
cream-enamel steel frame, nickel jacks with amber jewel lamps, ivory designation strips with engraved type, red and
black cloth cords with nickel plugs, toggle keys, and neon-orange nixie tubes that show the figures. The default is a
cord: Safari's search bar plugged into Google. TRUE SCALE: (a) the hook's nixie meter spells the $20 billion out in
full, every digit: $20,000,000,000; (b) a nixie meter that runs at Google's 2022 average rate, $634.19 a second, in
real time, from the word "second" (it shows what was paid while the viewer watched); (c) 1,000 jewel lamps = 1,000
iPhone searches in 2020: 949 amber (Google), 51 white (a rival).
Importing this module re-runs every check.
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
AIR = date(2027, 1, 14)                                      # Thu 14 Jan 2027, 06:30 IST (Wed 13 Jan, 8:00 pm ET)
assert AIR.weekday() == 3                                    # a Thursday
MID = "\u00b7"
APPROX = "\u2248"
TIMES = "\u00d7"
DIV = "\u00f7"
LQ, RQ = "\u201c", "\u201d"

# ------------------------------------------------------------------ (1) the court's opinion, 5 Aug 2024
OP_NAME = ("Memorandum Opinion, United States v. Google LLC, No. 1:20-cv-03010 (APM), US District Court for the "
           "District of Columbia (Judge Amit P. Mehta), ECF No. 1033")
OP_URL = "https://storage.courtlistener.com/recap/gov.uscourts.dcd.223205/gov.uscourts.dcd.223205.1033.0.pdf"
OP_DATE = date(2024, 8, 5)
assert OP_DATE.weekday() == 0                                # a Monday
PAY_2022 = 20_000_000_000        # $ Google's revenue-share payment to Apple in 2022, "an estimated $20 billion
#                                  (worldwide queries)", FOF 299, p. 107
PAY_YEAR = 2022
RIVAL_PCT_2020 = 5.1             # % of all search queries on iOS devices that went to a rival search engine, 2020
#                                  (p. 213; FOF 296: "Only 5.1% of all searches on iPhones are conducted on a GSE
#                                  other than Google")
RIVAL_YEAR = 2020
QUOTE_298 = ("In return for these default placements, Google pays Apple", "% of its ad revenue on Safari and Chrome")
# FOF 298, p. 107: the percentage is blacked out (redacted) in the public opinion; drawn as a black bar.

# ------------------------------------------------------------------ (2) Bloomberg via Yahoo Finance (lead 1)
BBG_NAME = "Bloomberg (Leah Nylen), Google Payments to Apple Reached $20 Billion in 2022, Cue Says (via Yahoo Finance)"
BBG_URL = "https://au.finance.yahoo.com/news/google-payments-apple-reached-20-220947331.html"
BBG_DATE = date(2024, 5, 2)                                  # "Updated 2 May 2024"

# ------------------------------------------------------------------ (3) 9to5Mac, the 2024 ruling (lead 2)
M9_24_NAME = "9to5Mac (Chance Miller), Google's $20B default search deal with Apple violates antitrust law, judge rules"
M9_24_URL = ("https://9to5mac.com/2024/08/05/"
             "googles-20b-default-search-deal-with-apple-violates-antitrust-law-judge-rules/")
M9_24_DATE = date(2024, 8, 5)

# ------------------------------------------------------------------ (4) the final judgment, 5 Dec 2025 (lead 3)
FJ_NAME = "Final Judgment, United States v. Google LLC, No. 20-cv-3010 (APM), ECF No. 1462"
FJ_URL = "https://www.justice.gov/atr/media/1421546/dl"
FJ_DATE = date(2025, 12, 5)
assert FJ_DATE.weekday() == 4                                # a Friday
DEAL_MAX_YEARS = 1               # "must expire after one year"
FJ_TERM_YEARS = 6                # the judgment expires six years from its effective date (description only)
M9_25_NAME = "9to5Mac (Marcus Mendes), Apple's deals with Google largely unaffected in antitrust case ruling"
M9_25_URL = "https://9to5mac.com/2025/09/02/apples-deals-with-google-largely-unaffected-in-antitrust-case-ruling/"
M9_25_DATE = date(2025, 9, 2)

# ------------------------------------------------------------------ (5) Google's appeal
MR_NAME = "MacRumors (Juli Clover), Google Appeals Antitrust Ruling, Says Apple Chose Its Search Engine 'Fair and Square'"
MR_URL = "https://www.macrumors.com/2026/05/22/google-search-monopoly-appeal/"
MR_DATE = date(2026, 5, 22)
DOJ_BRIEF_NAME = "Final Response Brief for the United States, D.C. Cir. Nos. 26-5023, 26-5047, 26-5049"
DOJ_BRIEF_URL = "https://www.justice.gov/atr/media/1470911/dl"
DOJ_BRIEF_DATE = date(2026, 10, 21)
GOOGLE_QUOTE = "prevailed in the marketplace fair and square"   # Google's brief (Br. 44), May 2026

# ------------------------------------------------------------------ computed
SECONDS_2022 = 365 * 24 * 60 * 60                            # 2022 was not a leap year
assert SECONDS_2022 == 31_536_000 and not (PAY_YEAR % 4 == 0)
PER_SEC = PAY_2022 / SECONDS_2022                            # $634.19 a second
assert abs(PER_SEC - 634.1958) < 1e-3
PER_SEC_SAY = round(PER_SEC)                                 # "about $634 every second"
assert PER_SEC_SAY == 634
PER_DAY = PAY_2022 / 365                                     # $54.8 million a day (description only)
assert abs(PER_DAY / 1e6 - 54.79) < 0.01
LAMPS = 1000                                                 # 1 lamp = 1 iPhone search (2020)
LAMPS_RIVAL = round(LAMPS * RIVAL_PCT_2020 / 100)            # 51 white lamps
LAMPS_GOOGLE = LAMPS - LAMPS_RIVAL                           # 949 amber lamps
assert (LAMPS_RIVAL, LAMPS_GOOGLE) == (51, 949)
GOOGLE_PCT_2020 = round(100 - RIVAL_PCT_2020, 1)             # 94.9% ("almost 95%", FOF 296)
assert GOOGLE_PCT_2020 == 94.9


def usd_full(v):
    return f"${v:,.0f}"


# ------------------------------------------------------------------ on-screen text (exactly as drawn)
Q_TXT = ["WHY DID GOOGLE", "PAY APPLE"]                      # the hook question; the meter completes it
PAY_FULL = usd_full(PAY_2022)                                # "$20,000,000,000"
assert PAY_FULL == "$20,000,000,000"
PAY_SHORT = "$20 BILLION"
HOOK_SUB = "IN ONE YEAR?"
HOOK_SRC = f"{PAY_YEAR} {MID} ESTIMATE, WORLDWIDE {MID} US v. GOOGLE, US DISTRICT COURT, D.C."

# the default (lines 2-3)
J_SAFARI = "SAFARI SEARCH BAR"
J_IPHONE = "iPHONE"
J_GOOGLE = "GOOGLE"
J_RIVALS = ["BING", "YAHOO", "DUCKDUCKGO", "ECOSIA"]          # other search engines, as jack names only (no figures)
DEFAULT_LAB = "DEFAULT"
ROUTE_HEAD = "WHERE A SAFARI SEARCH GOES"

# the payment (lines 4-5)
PAY_HEAD = "REVENUE SHARE"
PAY_LINE = "OF GOOGLE'S AD REVENUE ON SAFARI"
REDACT_NOTE = f"THE RULING BLACKS OUT THE PERCENTAGE {MID} AUG 2024"
SEC_HEAD = "AT THAT RATE, PAID WHILE YOU WATCH"
SEC_RATE = f"AT THE {PAY_YEAR} RATE: ABOUT ${PER_SEC_SAY} A SECOND"
SEC_MATH = f"$20 BILLION {DIV} 365 DAYS {DIV} 86,400 SECONDS {APPROX} ${PER_SEC_SAY}"
SEC_FIG = f"${PER_SEC_SAY}"
assert abs(20e9 / 365 / 86400 - PER_SEC) < 1e-9

# the default effect (lines 6-8)
LAMP_HEAD = "1,000 iPHONE SEARCHES"
LAMP_KEY = f"1 LAMP = 1 SEARCH {MID} {RIVAL_YEAR}"
LAMP_G = f"{LAMPS_GOOGLE} WENT TO GOOGLE"
LAMP_R = f"{LAMPS_RIVAL} TO A RIVAL"
RIVAL_TXT = f"{RIVAL_PCT_2020}%"                             # "5.1%"
assert RIVAL_TXT == "5.1%"
RIVAL_LAB = "WENT TO A RIVAL"
RIVAL_SRC = f"SEARCHES ON iPHONES {MID} {RIVAL_YEAR} {MID} COURT FINDING"
ADS_LAB = "EVERY SEARCH: A CHANCE TO SHOW ADS"

# the court (lines 9-10)
CT_HEAD = "US DISTRICT COURT, D.C."
CT_JUDGE = "JUDGE AMIT P. MEHTA"
CT_DATE = f"AUG 5, 2024"
CT_RULING = ["THE EXCLUSIVE DEALS", "VIOLATED ANTITRUST LAW"]
CT_NOTE = "SHERMAN ACT, SECTION 2"
AP_HEAD = "GOOGLE HAS APPEALED"
AP_QUOTE = [f"{LQ}PREVAILED IN THE MARKETPLACE", f"FAIR AND SQUARE{RQ}"]
AP_SRC = f"GOOGLE'S BRIEF, MAY 2026 {MID} D.C. CIRCUIT {MID} PENDING, DEC 2026"

# 2025 (line 11)
FJ_HEAD = "FINAL JUDGMENT"
FJ_DATE_TXT = "DEC 5, 2025"
KEY_PAY = "PAYMENTS"
KEY_EXCL = "EXCLUSIVE"
KEY_ON, KEY_OFF = "ON", "OFF"
FJ_RULES = ["DEALS END AFTER 1 YEAR", "APPLE MAY PROMOTE RIVALS"]

# the lesson (lines 12-14)
ONE_SETTING = "ONE SETTING"
LESSON_HEAD = "DEFAULTS: WORTH BILLIONS"
LESSON_SUB = "CHECK YOURS"
YOURS = ["SEARCH ENGINE", "AUTO-RENEWALS", "APP PERMISSIONS"]
YOURS_TXT = f"YOUR SEARCH ENGINE {MID} AUTO-RENEWALS {MID} APP PERMISSIONS"

SOURCES_TXT = f"Sources: US v. Google, D.D.C. ruling (Aug 2024), final judgment (Dec 2025) {MID} see description"
DISCLAIMER_TXT = "For education only. Not financial advice."

ALL_SCREEN = ([*Q_TXT, PAY_FULL, PAY_SHORT, HOOK_SUB, HOOK_SRC, J_SAFARI, J_IPHONE, J_GOOGLE, *J_RIVALS, DEFAULT_LAB,
               ROUTE_HEAD, PAY_HEAD, PAY_LINE, REDACT_NOTE, SEC_HEAD, SEC_RATE, SEC_MATH, SEC_FIG, LAMP_HEAD, LAMP_KEY,
               LAMP_G, LAMP_R, RIVAL_TXT, RIVAL_LAB, RIVAL_SRC, ADS_LAB, CT_HEAD, CT_JUDGE, CT_DATE, *CT_RULING,
               CT_NOTE, AP_HEAD, *AP_QUOTE, AP_SRC, FJ_HEAD, FJ_DATE_TXT, KEY_PAY, KEY_EXCL, *FJ_RULES, ONE_SETTING,
               LESSON_HEAD, LESSON_SUB, *YOURS, SOURCES_TXT, DISCLAIMER_TXT] + list(QUOTE_298))
assert not any(w in s.upper() for s in [*Q_TXT, PAY_FULL, HOOK_SUB] for w in ("MONOPOLY", "ILLEGAL"))   # the hook

if __name__ == "__main__":
    print(f"per second ${PER_SEC:.2f}, per day ${PER_DAY / 1e6:.1f}M, lamps {LAMPS_GOOGLE}+{LAMPS_RIVAL}")
