"""137_yahoo_44_billion_no: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: on 1 Feb 2008 Microsoft proposed to buy Yahoo! for $31 a share, half cash and half stock, a total equity
value of about $44.6 billion and a 62% premium over Yahoo's closing price of 31 Jan 2008. On 11 Feb 2008 Yahoo's board
said it had unanimously concluded that the proposal "substantially undervalues Yahoo!". In the first days of May 2008
Microsoft said it was willing to go to $33.00 a share; by Microsoft's account Yahoo insisted on at least $4 a share more,
"it has proven insufficient", and on 3 May 2008 Microsoft withdrew. Yahoo's chairman said the same day that the offer
"undervalued the company". Over the next eight years Google's advertising revenue grew from $21.1 billion (2008) to
$79.4 billion (2016) while Yahoo's revenue fell from $7.2 billion (2008) to $5.2 billion (2016). On 23 Jul 2016 Verizon
agreed to buy Yahoo's operating business for $4,825,800,000 in cash. After two data breaches were disclosed in 2016 the
price was cut by $350 million (21 Feb 2017), to about $4.48 billion, and the sale closed on 13 Jun 2017. Yahoo's stakes
in Alibaba and Yahoo Japan were not part of it: they stayed with the rest of Yahoo, renamed Altaba.
$4.48 billion is about a tenth of $44.6 billion (but Microsoft's 2008 price was for all of Yahoo, the stakes included).
Lesson: a business is worth its future cash, not its past headlines; "we're worth more" is a bet, not a fact.

PRIMARY SOURCES (all opened 26 Dec 2026; the SEC and Microsoft pages with curl, HTTP 200):
  1. Microsoft news release, "Microsoft Proposes Acquisition of Yahoo! for $31 per Share", Redmond, 1 Feb 2008:
     https://news.microsoft.com/source/2008/02/01/microsoft-proposes-acquisition-of-yahoo-for-31-per-share/
  2. Microsoft statement of 11 Feb 2008 filed with the SEC as Form 425 exhibit 99.1 (the lead's "Yahoo letter" link:
     it is Microsoft's response to Yahoo's rejection; it repeats $31, $44.6 billion, 62%):
     https://www.sec.gov/Archives/edgar/data/0001011006/000095012308001445/y48607exv99w1.htm
  3. Yahoo! press release, "Yahoo! Board of Directors Says Microsoft's Proposal Substantially Undervalues Yahoo!",
     Sunnyvale, 11 Feb 2008 (Yahoo 8-K exhibit 99.1, filed 11 Feb 2008):
     https://www.sec.gov/Archives/edgar/data/1011006/000095013408002131/f37925exv99w1.htm
  4. Microsoft news release, "Microsoft Withdraws Proposal to Acquire Yahoo!", 3 May 2008, with Steve Ballmer's letter
     to Jerry Yang: https://news.microsoft.com/source/2008/05/03/microsoft-withdraws-proposal-to-acquire-yahoo/
  5. Yahoo! press release, "Yahoo! Issues Statement in Response to Microsoft", 3 May 2008 (8-K exhibit 99.1, filed
     5 May 2008): https://www.sec.gov/Archives/edgar/data/1011006/000089161808000244/f40484exv99w1.htm
  6. Yahoo! Form 10-K for 2009 (filed 26 Feb 2010), revenues for 2008 (XBRL fact Revenues):
     https://www.sec.gov/Archives/edgar/data/1011006/000119312510043149/d10k.htm
  7. Yahoo! Form 10-K for 2016 (filed 1 Mar 2017), revenues for 2016:
     https://www.sec.gov/Archives/edgar/data/1011006/000119312517065791/d293630d10k.htm
  8. Google Inc. Form 10-K for 2010 (filed 11 Feb 2011), advertising revenues for 2008 (XBRL AdvertisingRevenue):
     https://www.sec.gov/Archives/edgar/data/1288776/000119312511032930/d10k.htm
  9. Alphabet Inc. Form 10-K for 2016 (filed 3 Feb 2017), Google advertising revenues for 2016:
     https://www.sec.gov/Archives/edgar/data/1652044/000165204417000008/goog10-kq42016.htm
 10. Yahoo! Form 8-K filed 25 Jul 2016 (Item 1.01, the Stock Purchase Agreement of 23 Jul 2016 with Verizon):
     https://www.sec.gov/Archives/edgar/data/1011006/000119312516656036/d178500d8k.htm
 11. Verizon and Yahoo joint news release "Verizon and Yahoo amend terms of definitive agreement", 21 Feb 2017
     (Verizon 8-K exhibit 99.1): https://www.sec.gov/Archives/edgar/data/732712/000119312517049433/d331353dex991.htm
 12. Altaba Inc. (formerly Yahoo!) Form 8-K filed 19 Jun 2017 (Item 8.01: "On June 13, 2017, Yahoo! Inc. completed the
     sale of its operating business to Verizon"): https://www.sec.gov/Archives/edgar/data/1011006/000119312517206955/d389206d8k.htm
 13. Reuters via Fortune, "Verizon Closes Yahoo Acquisition, Marking End of an Era", 13 Jun 2017 ("closed its $4.48
     billion acquisition of Yahoo's core business"; "two data breaches that Yahoo disclosed last year"; Altaba's assets
     "its 15.5% stake in Alibaba and a 35.5% holding in Yahoo Japan"):
     https://fortune.com/2017/06/13/verizon-closes-yahoo-acquisition/
     (the lead's CNBC article of the same day answers 403 to this machine; Fortune is the lead's second named outlet.)

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen, pinned to the constants. Importing this module re-runs every check (quietly; run it as a
script to print the figures). Currency: US dollars, nominal (no inflation adjustment).

The film's world is THE SALEROOM AFTER HOURS: an auction house's saleroom at night, oxblood silk walls, gilt frames,
picture lights, a black-glass bid board with gold-leaf figures, a mahogany rostrum and gavel. Gold leaf is the unit of
every sum: 1 LEAF = $100 MILLION, so Microsoft's offer is 446 leaves and Verizon's final price 44.8.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ---------------------------------------------------------------- the 2008 offer (source 1, confirmed by source 2)
# "Microsoft Corp. ... today announced that it has made a proposal to the Yahoo! Inc. ... Board of Directors to acquire all
#  the outstanding shares of Yahoo! common stock for per share consideration of $31 representing a total equity value of
#  approximately $44.6 billion. ... one-half cash and one-half Microsoft common stock. The offer represents a 62 percent
#  premium above the closing price of Yahoo! common stock on Jan. 31, 2008."
MS_URL = "https://news.microsoft.com/source/2008/02/01/microsoft-proposes-acquisition-of-yahoo-for-31-per-share/"
OFFER_DATE = date(2008, 2, 1)
CLOSE_REF = date(2008, 1, 31)                    # the premium is over this day's close
OFFER_PER_SHARE = 31                             # US$ a share
OFFER_B = 44.6                                   # US$ billion, "approximately", total equity value
PREMIUM_PCT = 62
CASH_SHARE = 0.5                                 # one-half cash, one-half Microsoft stock
assert OFFER_DATE.weekday() == 4                 # Friday, 1 Feb 2008
assert CLOSE_REF.weekday() == 3                  # Thursday, the last trading day before the release
IMPLIED_CLOSE = OFFER_PER_SHARE / (1 + PREMIUM_PCT / 100)
assert 19.0 < IMPLIED_CLOSE < 19.3               # implied close about $19.1-19.2 (not shown; the bars are drawn to ratio)
BAR_RATIO = 1 + PREMIUM_PCT / 100                # the offer bar is 1.62 x the close bar
assert abs(BAR_RATIO - 1.62) < 1e-9
IMPLIED_SHARES_B = OFFER_B / OFFER_PER_SHARE     # about 1.44 billion shares (consistency check only)
assert 1.4 < IMPLIED_SHARES_B < 1.5

# ---------------------------------------------------------------- the reply (source 3)
# "YAHOO! BOARD OF DIRECTORS SAYS MICROSOFT'S PROPOSAL SUBSTANTIALLY UNDERVALUES YAHOO!  Sunnyvale, Calif., February 11,
#  2008 - ... has unanimously concluded that the proposal is not in the best interests of Yahoo! and our stockholders.
#  After careful evaluation, the Board believes that Microsoft's proposal substantially undervalues Yahoo! including our
#  global brand, large worldwide audience, significant recent investments in advertising platforms and future growth
#  prospects, free cash flow and earnings potential, as well as our substantial unconsolidated investments."
YH_REJECT_URL = "https://www.sec.gov/Archives/edgar/data/1011006/000095013408002131/f37925exv99w1.htm"
REJECT_DATE = date(2008, 2, 11)
REJECT_HEADLINE = "YAHOO! BOARD OF DIRECTORS SAYS MICROSOFT'S PROPOSAL SUBSTANTIALLY UNDERVALUES YAHOO!"
assert (REJECT_DATE - OFFER_DATE).days == 10

# ---------------------------------------------------------------- the raise and the walk-away (sources 4, 5)
# Ballmer to Yang, 3 May 2008: "we conveyed our willingness to raise our offer to $33.00 per share ... Yet it has proven
# insufficient, as your final position insisted on Microsoft paying yet another $5 billion or more, or at least another
# $4 per share above our $33.00 offer."  Release: "Microsoft Corp. ... today announced that it has withdrawn its proposal".
# Yahoo, 3 May 2008 (Roy Bostock, chairman): "our independent board and our management have been steadfast in our belief
# that Microsoft's offer undervalued the company".
MS_WITHDRAW_URL = "https://news.microsoft.com/source/2008/05/03/microsoft-withdraws-proposal-to-acquire-yahoo/"
YH_MAY_URL = "https://www.sec.gov/Archives/edgar/data/1011006/000089161808000244/f40484exv99w1.htm"
RAISED_PER_SHARE = 33                            # US$ a share, Microsoft's stated willingness (by its own account)
YAHOO_ASK_MORE = 4                               # "at least another $4 per share" (Microsoft's account)
WITHDRAW_DATE = date(2008, 5, 3)
assert WITHDRAW_DATE.weekday() == 5              # a Saturday
assert RAISED_PER_SHARE + YAHOO_ASK_MORE == 37   # Yahoo's ask by Microsoft's account (not shown as a figure)
MS_QUOTE = "IT HAS PROVEN INSUFFICIENT"          # Ballmer's letter, exact words
YH_QUOTE = "UNDERVALUED THE COMPANY"             # Yahoo's 3 May 2008 statement, exact words

# ---------------------------------------------------------------- the shrinking core (sources 6-9, SEC XBRL facts)
YH_REV_2008 = 7_208_502_000                      # Yahoo 10-K FY2009, Revenues 2008 (US$)
YH_REV_2016 = 5_169_135_000                      # Yahoo 10-K FY2016, Revenues 2016
GOOG_AD_2008 = 21_129_000_000                    # Google 10-K FY2010, AdvertisingRevenue 2008
GOOG_AD_2016 = 79_383_000_000                    # Alphabet 10-K FY2016, Google advertising revenues 2016
YH_REV_08_B, YH_REV_16_B = round(YH_REV_2008 / 1e9, 1), round(YH_REV_2016 / 1e9, 1)
GOOG_08_B, GOOG_16_B = round(GOOG_AD_2008 / 1e9, 1), round(GOOG_AD_2016 / 1e9, 1)
assert (YH_REV_08_B, YH_REV_16_B, GOOG_08_B, GOOG_16_B) == (7.2, 5.2, 21.1, 79.4)
assert YH_REV_2016 < YH_REV_2008                 # "Yahoo shrank": revenue down
YH_DROP = 1 - YH_REV_2016 / YH_REV_2008
assert 0.28 < YH_DROP < 0.29                     # -28% (not shown)
GOOG_X = GOOG_AD_2016 / GOOG_AD_2008
assert 3.7 < GOOG_X < 3.8                        # "poured into Google": 3.8 x (not shown as a figure)

# ---------------------------------------------------------------- the Verizon sale (sources 10-13)
# 8-K 25 Jul 2016: "The consideration to be paid by Verizon to Yahoo in connection with the Sale is $4,825,800,000 in
#  cash, subject to certain adjustments". 21 Feb 2017 release: "agreed to reduce the price Verizon will pay to acquire
#  Yahoo's operating business by $350 million ... Verizon's acquisition of Yahoo - now valued at approximately $4.48
#  billion in cash, subject to closing adjustments". Altaba 8-K: "On June 13, 2017, Yahoo! Inc. completed the sale of its
#  operating business to Verizon". Reuters/Fortune 13 Jun 2017: "closed its $4.48 billion acquisition of Yahoo's core
#  business"; "two data breaches that Yahoo disclosed last year".
VZ_AGREE_DATE = date(2016, 7, 23)
VZ_ORIGINAL = 4_825_800_000
VZ_CUT = 350_000_000
VZ_AMEND_DATE = date(2017, 2, 21)
VZ_CLOSE_DATE = date(2017, 6, 13)
BREACHES = 2
BREACH_YEAR = 2016
VZ_FINAL = VZ_ORIGINAL - VZ_CUT
assert VZ_FINAL == 4_475_800_000
VZ_ORIG_B, VZ_FINAL_B = round(VZ_ORIGINAL / 1e9, 2), round(VZ_FINAL / 1e9, 2)
assert (VZ_ORIG_B, VZ_FINAL_B) == (4.83, 4.48)   # "$4.83 billion" -> "about $4.48 billion" (as the release says)
assert VZ_CLOSE_DATE.weekday() == 1              # Tuesday ("Verizon said on Tuesday")
YEARS_LATER = VZ_CLOSE_DATE.year - OFFER_DATE.year
assert YEARS_LATER == 9 and 9.3 < (VZ_CLOSE_DATE - OFFER_DATE).days / 365.25 < 9.4   # "nine years later"

# ---------------------------------------------------------------- a tenth
RATIO = VZ_FINAL / (OFFER_B * 1e9)
assert 0.0995 < RATIO < 0.1010                   # $4.48B / $44.6B = 0.100: "a tenth"
assert abs(VZ_FINAL_B / OFFER_B - 0.1) < 0.001

# ---------------------------------------------------------------- gold leaf: 1 leaf = $100 million (true scale)
LEAF_USD = 100_000_000
OFFER_LEAVES = OFFER_B * 1e9 / LEAF_USD
assert abs(OFFER_LEAVES - 446) < 1e-6            # 446 leaves
ORIG_LEAVES = VZ_ORIGINAL / LEAF_USD
CUT_LEAVES = VZ_CUT / LEAF_USD
FINAL_LEAVES = VZ_FINAL / LEAF_USD
assert abs(ORIG_LEAVES - 48.258) < 1e-9 and CUT_LEAVES == 3.5 and abs(FINAL_LEAVES - 44.758) < 1e-9
assert round(FINAL_LEAVES, 1) == 44.8 and round(ORIG_LEAVES, 1) == 48.3
assert abs(FINAL_LEAVES / OFFER_LEAVES - RATIO) < 1e-12
LEAF_COLS = 22                                   # the leaf panels: 22 leaves a row
assert OFFER_LEAVES == 20 * LEAF_COLS + 6        # 20 full rows + 6


# ---------------------------------------------------------------- formatting
def usd_b(x, d=1):
    return f"${x:.{d}f} BILLION"


DOT = "\u00b7"
MINUS = "\u2212"
APPROX = "\u2248"

# ---------------------------------------------------------------- what the film puts on screen
OFFER_TXT = "$" + f"{OFFER_B:.1f}" + " BILLION"                        # "$44.6 BILLION"
OFFER_Q_TXT = OFFER_TXT + "?"                                         # "$44.6 BILLION?"
OFFER_NUM_TXT = "$" + f"{OFFER_B:.1f}"                                 # "$44.6" (the hook, over BILLION?)
VZ_ORIG_SHORT = f"${VZ_ORIG_B:.2f}B"                                  # "$4.83B"
VZ_FINAL_SHORT = f"${VZ_FINAL_B:.2f}B"                                # "$4.48B"
VZ_CUT_SHORT = f"{MINUS}${VZ_CUT // 1_000_000}M"                      # "−$350M"
OFFER_SHORT = f"${OFFER_B:.1f}B"                                      # "$44.6B"
PER_SHARE_TXT = f"${OFFER_PER_SHARE}"                                 # "$31"
PREMIUM_TXT = f"+{PREMIUM_PCT}%"                                      # "+62%"
RAISED_TXT = f"${RAISED_PER_SHARE}"                                   # "$33"
YH_08_TXT, YH_16_TXT = f"${YH_REV_08_B:.1f}B", f"${YH_REV_16_B:.1f}B"  # "$7.2B", "$5.2B"
GOOG_08_TXT, GOOG_16_TXT = f"${GOOG_08_B:.1f}B", f"${GOOG_16_B:.1f}B"  # "$21.1B", "$79.4B"
VZ_ORIG_TXT = f"${VZ_ORIG_B:.2f} BILLION"                             # "$4.83 BILLION"
VZ_FINAL_TXT = f"${VZ_FINAL_B:.2f} BILLION"                           # "$4.48 BILLION"
VZ_CUT_TXT = f"{MINUS}${VZ_CUT // 1_000_000} MILLION"                 # "−$350 MILLION"
TENTH_TXT = "1/10"
LEAF_KEY = "1 LEAF = $100 MILLION"
OFFER_LEAVES_TXT = f"{int(OFFER_LEAVES)} LEAVES"                      # "446 LEAVES"
FINAL_LEAVES_TXT = f"{FINAL_LEAVES:.1f} LEAVES"                       # "44.8 LEAVES"
ORIG_LEAVES_TXT = f"{ORIG_LEAVES:.1f} LEAVES"                         # "48.3 LEAVES"
CUT_LEAVES_TXT = f"{MINUS}{CUT_LEAVES:.1f} LEAVES"                    # "−3.5 LEAVES"
SOURCES_TXT = "Sources: Microsoft, Yahoo & Verizon releases, SEC filings (2008\u20132017) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert (OFFER_TXT, PER_SHARE_TXT, PREMIUM_TXT, RAISED_TXT) == ("$44.6 BILLION", "$31", "+62%", "$33")
assert (OFFER_NUM_TXT, VZ_ORIG_SHORT, VZ_FINAL_SHORT, VZ_CUT_SHORT) == ("$44.6", "$4.83B", "$4.48B", "\u2212$350M")
assert (YH_08_TXT, YH_16_TXT, GOOG_08_TXT, GOOG_16_TXT) == ("$7.2B", "$5.2B", "$21.1B", "$79.4B")
assert (VZ_ORIG_TXT, VZ_FINAL_TXT, VZ_CUT_TXT) == ("$4.83 BILLION", "$4.48 BILLION", "\u2212$350 MILLION")
assert (OFFER_LEAVES_TXT, FINAL_LEAVES_TXT, ORIG_LEAVES_TXT, CUT_LEAVES_TXT) == (
    "446 LEAVES", "44.8 LEAVES", "48.3 LEAVES", "\u22123.5 LEAVES")

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_") and not isinstance(v, list):
            print(f"{k:20s} {v}")
