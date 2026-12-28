"""L031_buffett: every number the film shows or says (stage 1, 28 Dec 2026). READ THIS BEFORE ANY CHAPTER.

"Warren Buffett's 'Dumbest' Stock Is Now Worth $1.2 Trillion". Long film, 16:9, 6 chapters + a finale, airs Fri 15 Jan
2027, 23:30 IST. A NEW topic (planned as L011_buffett, never made). NO NEW RESEARCH: every fact, figure, date and quote
comes from pipeline/specs/L031_buffett_research.py and pipeline/specs/L031_buffett_sources.md (built by the researcher on
28 Dec 2026).

Layout of this file:
  1. this docstring: the film's honesty notes and care rules, then the research file's docstring VERBATIM (its sources,
     tag by tag)
  2. THE MODEL BLOCK: lines 188-680 of pipeline/specs/L031_buffett_research.py copied VERBATIM (constants with their
     source comments, FLOAT, TABLE, PRICE, QUOTES, BET, SUCCESSION, the derived values, TRUE_SCALE, every assert,
     TITLE_IDEA, TIME_SENSITIVE, LEFT_OUT, STORY). Checked equal line by line by stage 1. LATER STAGES NEVER EDIT IT.
  3. THE FILM BLOCK (stage 1): formatters, dated source labels, the units, every on-screen string of chapter 1, the
     voice's figures for chapters 2-6 (asserted now, so later stages only lay them out), CHAPTERS (J signs), PAYOFF (U
     signs), DISCLAIMER, LEGEND.
  4. Later stages ADD their own blocks at the END (never inside 2 or 3).
`python3 films/L031_buffett/facts.py` re-runs every assert and prints a summary.

CARE RULES: WARREN BUFFETT DIED ON 1 DEC 2026, AGED 96 ([BRK-PR-1201-26]; CNBC 1 Dec 2026)
- Past tense for him throughout ("he wrote", "he said"); never "Buffett says / is". The company may be present tense.
- His death is stated ONCE, plainly (date and age), in chapter V where the succession is told (line 75: "Warren Buffett
  died on 1 December 2026. He was 96."). Never in the hook, the title, the thumbnail or the description's first line.
  No cause (none was disclosed), no eulogy, no sentimental music cue, nothing about his estate or the stock's reaction.
  On screen at line 75: plain type only (the date and age, the source line); no black band, no candle, no portrait cue.

HONESTY NOTES (the brief, 28 Dec 2026; keep them in every chapter)
- Quotes only exactly as QUOTES / the Q_ constants give them, with the year and source on screen. "Rule No. 1: never lose
  money" is NOT used (no primary text). Fear/greed is the 1986 letter's wording (QUOTES["fearful_1986"]), not the 2008
  op-ed's. A quote the narrator reads is shown on a typed LETTER PAGE (a RECREATION quoting only the published words,
  listed in photos.json recreations), never typed as a caption as well (show a phrase one way).
- The 1964-65 share prices ($12.375 at 30 Sep 1964, $18.50 at 30 Sep 1965) are DERIVED from Berkshire's table, not printed
  by Berkshire: "about" / IMPLIED on screen if used. The film uses $7.50 (Dec 1962, READ) and the tender's $11.375 (READ).
- The record (19.7% vs 10.5% a year, 1965-2025; 6,099,294% vs 46,061%) is BERKSHIRE'S OWN TABLE (2025 letter): attribute
  it. Show the honest part too: the last decade (2016-25: 14.3% vs 14.8%: the index won), the worst years (-48.7% in
  1974, -31.8% in 2008), beat the index in 40 of 61 years.
- $1,000 in 1965 -> about $61 million vs about $462,000: COMPUTED FROM BERKSHIRE'S TABLE (label it).
- Market value / share price: the dated closes (18 Dec 2026: $863,236.63; market value about $1.2 trillion = 1,418,900
  A-equivalent shares at 30 Sep 2026 x that close = $1.22T, COMPUTED; CNBC: $1.2 trillion at the 1 Dec 2026 close). Say
  "AS OF" on screen. The 24 Dec close is unresolved: never shown.
- "$200 billion" is his own 2010 WHAT-IF (CNBC, 18 Oct 2010), not an accounting loss; never merged with the separate
  "$100 billion or so" NICO-for-Berkshire mistake (not used).
- NO INVESTMENT ADVICE, NO ENDORSEMENTS: Berkshire, GEICO, See's, Coca-Cola, BNSF, Apple, National Indemnity named in
  plain type only; no company logo drawn as artwork (credited real photos showing signage are fine). The voice says
  plainly (line 91) that past results don't predict future returns and nothing is a recommendation to buy any share.
  On screen: "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE" and "NOT AFFILIATED WITH BERKSHIRE HATHAWAY" (DISCLAIMER).
- The index-fund advice is quoted from his 2013 letter WITHOUT the fund brand in its parenthesis.
- NO POLITICS.
- USD. Rupees only for one A share (research: a_share_inr at USD_INR) with its rate and date, if a later stage wants it
  (not used in chapter 1).

THE RESEARCH FILE'S DOCSTRING, VERBATIM:
Research for long film L031_buffett (7-9 min, airs Fri 15 Jan 2027, 23:30 IST). Fact base only: no script.

Planned as L011_buffett ("Warren Buffett: How the Fortune Was Actually Built", pillar founder, never written).
The script and film agents must use these figures and must not go beyond them. Researched 2026-12-28 (UTC).

!! CONTEXT THE SCRIPT MUST RESPECT: Warren Buffett died on 1 December 2026, aged 96 ([BRK-PR-1201-26]; CNBC, CBS
News, NPR, Bloomberg and Forbes reported it the same day). No cause was disclosed: say nothing about it. Before that:
CEO until 31 Dec 2025, Greg Abel CEO from 1 Jan 2026, Buffett Chairman Emeritus from 18 Sep 2026 with his son Howard
G. Buffett as Chairman ([BRK-PR-0918-26]). The film airs 45 days after his death: plain past tense, factual, no
eulogy, no hero worship (FILM_BRIEF), and never "Buffett is", "Buffett says" for the present.

Units: US$ unless stated. M = million, B = billion. "%" in the record table is the yearly change.
READ    = the page / PDF was opened today and the figure read there (Berkshire PDFs were downloaded and read in full).
SECOND  = seen only second-hand: a news report quoting the source, a search-result snippet, or a data aggregator.
DERIVED = computed here from READ figures (arithmetic shown below and asserted).
nytimes.com refused automated fetches, so the 2008 op-ed wording is SECOND. Letter dates are the signing dates.

Sources (tag, date, what was taken):
  [BRK-2014] Berkshire Hathaway 2014 annual letter + "Berkshire - Past, Present and Future" (signed 27 Feb 2015),
          berkshirehathaway.com/letters/2014ltr.pdf. READ. Stanton's letter of 6 May 1964 offered to buy 225,000
          shares "for $11.375 per share"; 1,583,680 shares outstanding, BPL owned "About 7%"; Buffett had answered
          "$11.50" and Stanton said "Fine, we have a deal"; "That was a monumentally stupid decision."; board minutes
          29 Jul 1954: "The textile industry in New England started going out of business forty years ago."; 1955
          merger: "fourteen plants and 10,000 employees"; next seven years an overall loss, net worth shrank 37%,
          nine plants closed; "I purchased BPL's first shares of Berkshire in December 1962"; "The stock was then
          selling for $7.50, a wide discount from per-share working capital of $10.25 and book value of $20.20";
          "like picking up a discarded cigar butt that had one puff remaining in it"; Stanton's price "50% above the
          cost of our original purchases"; "By April 1965, BPL owned 392,633 shares (out of 1,017,547 then
          outstanding) and at an early-May board meeting we formally took control"; "what was an eighth of a point
          to either of us?"; "more than 25% of BPL's capital invested in a terrible business"; "I became the dog who
          caught the car."; net worth $55M (1955) -> $22M (end of fiscal 1964), bank debt $2.5M; "During the 18
          years following 1966, we struggled unremittingly with the textile business"; "In 1985, I finally threw in
          the towel and closed the operation."; NICO "Early in 1967 ... $8.6 million"; buying NICO for Berkshire not
          BPL: "I simply made a colossal mistake", it "eventually diverted $100 billion or so from BPL partners to a
          collection of strangers"; Waumbec Mills bought 1975, "a disaster"; GEICO 1951: "put 65% of my $9,800 net
          worth into its shares"; taking $11.375 would have given BPL "about 40%" a year on Berkshire; See's 1972:
          "about $4 million pre-tax while utilizing only $8 million of net tangible assets", asking $30M, bought for
          $25M ("three times net tangible assets made me gulp"); "To date, See's has earned $1.9 billion pre-tax, with
          its growth having required added investment of only $40 million."; "(Envision rabbits breeding.)"; float
          table 1970 $39M, 1980 $237M, 1990 $1,632M, 2000 $27,871M, 2010 $65,832M, 2014 $83,921M; NICO deal: "Fifteen
          minutes later, we had a deal", a "1 1/2-page" homemade contract, "Neither side used a lawyer"; National
          Indemnity GAAP net worth $111B (2014); per-share book value "$19 to $146,186" (1965-2014).
  [BRK-2025] Berkshire 2025 annual letter, the first by Greg Abel as CEO (signed 28 Feb 2026), 2025ltr.pdf. READ.
          Performance table 1965-2025 (all 61 yearly rows copied into TABLE below); "Compounded Annual Gain -
          1965-2025" 19.7% vs 10.5%; "Overall Gain - 1964-2025" 6,099,294% vs 46,061%; note: 1965 and 1966 years
          ended 9/30, 1967 = 15 months to 12/31. Float "stood at $176 billion" at end-2025, "$171 billion at the end of
          2024 and from $88 billion at the end of 2015"; float = "the capital we hold to pay future losses and, in the
          meantime, invest for Berkshire's benefit"; "Our cash and U.S. Treasury holdings now exceed $370 billion.";
          operating earnings $44.5B (2025); "nearly 400,000 employees"; BNSF "acquired ... in 2010 with an equity value
          of $34.5 billion", 2025 dividends to Berkshire $4.4B (5-yr average $4.1B); Dec 31 2025 holdings: Apple 1.6%,
          cost $6,255M, market value $61,962M, 2025 dividends $280M; Coca-Cola 9.3%, cost $1,299M, value $27,964M,
          dividends $816M; "At Berkshire's scale, the math of compounding works against us"; Warren continues as
          Chairman (Feb 2026).
  [BRK-2024] 2024 letter (signed 22 Feb 2025), Buffett's last. READ. "Sixty years ago, present management took
          control of Berkshire. That move was a mistake - my mistake - and one that plagued us for two decades.";
          "In 1965, the company did not pay a dime of income tax"; in 2024 it "paid far more in corporate income tax
          than the U.S. government had ever received from any company"; "four payments to the IRS that totaled $26.8
          billion. That's about 5% of what all of corporate America paid."; one cash dividend ever: 3 Jan 1967,
          "$101,755 or 10 cents per A share"; cash tax payments to the U.S. Treasury "now aggregate more than $101
          billion"; "a $1 million check every 20 minutes throughout all of 2024" would still have fallen short;
          float "money-up-front, loss-payments-later"; over two decades $32B after-tax underwriting profit while
          "our float has grown from $46 billion to $171 billion"; table 1965-2024: 19.9% vs 10.4%, 5,502,284% vs 39,054%.
  [BRK-2021] 2021 letter (26 Feb 2022). READ. "From an $8.6 million purchase of National Indemnity in 1967";
          float "money we hold and can invest but that does not belong to us"; "Berkshire's total float has grown from
          $19 million when we entered the insurance business to $147 billion" (includes "a relatively small sum
          derived from life insurance"); "So far, this float has cost us less than nothing."; Apple year-end 2021:
          907,559,761 shares, cost $31,089M, market value $161,155M; Apple paid Berkshire $785M dividends in 2021.
  [BRK-2009] 2009 letter (26 Feb 2010). READ. "Our float has grown from $16 million in 1967, when we entered the
          business, to $62 billion at the end of 2009." (P/C only; [BRK-2021]'s $19M includes life insurance.)
  [BRK-2022] 2022 letter (25 Feb 2023). READ. Float $147B -> $164B in 2022; since 1967 float "increased 8,000-fold";
          Coca-Cola: "In August 1994 ... completed its seven-year purchase of the 400 million shares", "total cost was
          $1.3 billion"; dividend $75M (1994) -> $704M (2022), "just as certain as birthdays".
  [BRK-2020] 2020 letter (27 Feb 2021). READ. Float $138B; Apple: "We began buying Apple stock late in 2016 and by
          early July 2018, owned slightly more than one billion Apple shares (split-adjusted)"; year-end 2020: 907,559,761
          shares, cost $31,089M, value $120,424M.
  [BRK-2016] 2016 letter (25 Feb 2017). READ. Ajit Jain joined "on a Saturday in 1986" without "a day's experience
          in the insurance business"; "If there were ever to be another Ajit and you could swap me for him, don't
          hesitate. Make the trade!"; Apple year-end 2016: 61,242,652 shares, cost $6,747M.
  [BRK-2017] 2017 letter (24 Feb 2018). READ. The bet: made 19 Dec 2007, ten years 2008-2017; Protege Partners picked
          five funds-of-funds (200+ hedge funds); fees "averaging a staggering 2 1/2% of assets or so" a year; final
          gains A 21.7%, B 42.3%, C 87.7%, D 2.8% (liquidated 2017, nine years), E 27.0% vs S&P index fund 125.8%;
          average annual 2.0 / 3.6 / 6.5 / 0.3 / 2.4% vs 8.5%; "Performance comes, performance goes. Fees never
          falter."; Girls Inc. of Omaha received $2,222,279 instead of $1 million; Buffett's outlay $318,250
          (zero-coupon Treasuries, switched in 2012 into 11,200 Berkshire B shares). Apple year-end 2017: 166,713,209
          shares, cost $20,961M, value $28,213M.
  [BRK-2018] 2018 letter (23 Feb 2019). READ. Apple year-end 2018: 255,300,329 shares (before the 4-for-1 split of
          2020), cost $36,044M, value $40,271M.
  [BRK-2013] 2013 letter (28 Feb 2014). READ. Bequest for his wife: "Put 10% of the cash in short-term government
          bonds and 90% in a very low-cost S&P 500 index fund. (I suggest Vanguard's.)" [the film drops the
          parenthesis: no fund brand]; "A low-cost S&P 500 index fund will achieve this goal."; "circle of competence".
  [BRK-2023] 2023 letter (24 Feb 2024). READ. "One investment rule at Berkshire has not and will not change: Never
          risk permanent loss of capital."
  [BRK-2007] 2007 letter (Feb 2008). READ. See's: bought for $25M when sales were $30M and pre-tax earnings "less
          than $5 million"; 2007 sales $383M, pre-tax $82M; capital needed $8M -> $40M, "we have had to reinvest only $32
          million since 1972"; pre-tax earnings since 1972 "have totaled $1.35 billion"; 16M -> 31M pounds of candy.
  [BRK-1996] 1996 letter (28 Feb 1997). READ. GEICO "became a wholly-owned subsidiary of Berkshire on January 2,
          1996" (51% owned at year-end 1995); "the best way to own common stocks is through an index fund that charges
          minimal fees"; circle of competence; "If you aren't willing to own a stock for ten years, don't even think
          about owning it for ten minutes."
  [BRK-1995] 1995 letter (1 Mar 1996). READ. Buffett bought GEICO four times in 1951, 350 shares for $10,282, worth
          $13,125 at year-end, "more than 65% of my net worth"; sold 1952 for $15,259; that stock grew "to about $1.3
          million" in 20 years; Berkshire bought "a large interest" in the second half of 1976; "By yearend 1980, we had
          put $45.7 million into GEICO and owned 33.3% of its shares", ~50% by 1995 through GEICO's buybacks; "in 1995,
          we agreed to pay $2.3 billion for the half of the company we didn't own."
  [BRK-1988/89] 1988 letter (28 Feb 1989): "our favorite holding period is forever"; 14,172,500 Coca-Cola shares,
          cost $592.54M. 1989 letter (2 Mar 1990): 23,350,000 shares, cost $1,023.92M; "It's far better to buy a
          wonderful company at a fair price than a fair company at a wonderful price." READ.
  [BRK-1986] 1986 letter (27 Feb 1987). READ. "we simply attempt to be fearful when others are greedy and to be
          greedy only when others are fearful."
  [BRK-AR23/24/25] Annual reports 2023-2025 (10-K sections). READ. Float $123B (2018), $129B (2019), $169B (2023);
          Apple market value $119.0B (end-2022), $174.3B (end-2023); proceeds from equity sales $40.6B (2023), $143.4B
          (2024), $30.7B (2025).
  [BRK-Q3-26] Q3 2026 earnings release and Form 10-Q (7 Nov 2026), berkshirehathaway.com/news/nov0726.pdf and
          /qtrly/3rdqtr26.pdf. READ. At 30 Sep 2026: insurance and other held "cash, cash equivalents and U.S. Treasury
          Bills (net of payables for purchases in September that settled in October) of $352.3 billion"; balance
          sheet: cash $36,034M + T-bills $336,735M (insurance and other) + cash $4,666M (railroad, utilities, energy);
          payable for T-bill purchases $20,489M; float "approximately $178.5 billion"; shareholders' equity $761.4B;
          1,418,900 Class A equivalent shares; buybacks $14.4B in Jan-Sep 2026; operating earnings Q3 2026 $12,705M;
          top five holdings Alphabet, American Express, Apple, Bank of America, Coca-Cola.
  [BRK-PR-0505-25] Berkshire release, 5 May 2025. READ. At the Q&A before the 3 May 2025 meeting Buffett said he
          would recommend Greg Abel as CEO; on 4 May 2025 the board voted unanimously: Abel President and CEO effective
          1 Jan 2026; "Warren Buffett will remain the Chairman".
  [BRK-PR-1110-25] Release with Buffett's Thanksgiving letter, 10 Nov 2025. READ. "I will no longer be writing
          Berkshire's annual report or talking endlessly at the annual meeting. As the British would say, I'm 'going
          quiet.'"; "Our stock price will move capriciously, occasionally falling 50% or so as has happened three times
          in 60 years under present management."; "a decade or two from now, there will be many companies that have
          done better than Berkshire; our size takes its toll."; "Decide what you would like your obituary to say and
          live the life to deserve it."; "Kindness is costless but also priceless."; Ajit Jain "born and raised in
          India"; Jack Ringwalt "founded National Indemnity and sold it to Berkshire in 1967".
  [BRK-PR-0714-26] Release, 14 Jul 2026. READ. Gift of 12,000,000 B shares; "My goal is to dispose of all of my
          Berkshire shares within about eight years"; remaining shares to the four foundations "by December 31, 2034".
  [BRK-PR-0918-26] Release + Buffett letter, 18 Sep 2026. READ. Buffett named Chairman Emeritus, stays a director;
          Howard G. Buffett (director since 1993) elected Chairman. Letter: "I have served Berkshire since 1965.";
          "taking the reins at the age of 34"; "Greg runs the company; Howard will guard its culture and values";
          "Father Time always wins."; "The company is in excellent hands".
  [BRK-PR-1116-26] Release, 16 Nov 2026 (his last Thanksgiving message). READ. 6,150 A shares converted to 9,225,000 B
          and given to four family foundations; he then owned 182,140 A + 1,162 B; "Last Thanksgiving I wrote that
          kindness is costless but also priceless. A year later, I would only add that it compounds, and at a better
          rate than anything Charlie and I ever bought."
  [BRK-PR-1201-26] Release, 1 Dec 2026. READ. "Warren E. Buffett, its Chairman Emeritus, passed away peacefully
          today at the age of 96." Attached tribute by Greg Abel: born in Omaha in 1930; "In 1965, he took control of
          Berkshire Hathaway, then a struggling New England textile mill."; "he turned the same mill that for years had
          paid no income tax into one that paid the largest corporate tax bill in American history."
  [BRK-PR-26] Other 2026 releases. READ. OxyChem acquired 2 Jan 2026 ($9.7B); Taylor Morrison: agreed 31 May 2026
          ($8.5B), completed 24 Jul 2026.
  [BRK-BNSF] Berkshire/BNSF release, 3 Nov 2009: $100 a share for the 77.4% not owned, "valued at approximately $44
          billion, including $10 billion of outstanding BNSF debt, making it the largest acquisition in Berkshire
          Hathaway history"; Buffett: "Berkshire's $34 billion investment in BNSF"; "it's an all-in wager on the
          economic future of the United States ... I love these bets." Merger closed 12 Feb 2010 (release). READ.
  [SEC-13F] Berkshire's Form 13F-HR filings, sec.gov (information tables summed for APPLE INC). READ. Apple shares:
          30 Jun 2018 251,955,877 (pre-split; x4 = 1.008 bn); 30 Jun 2023 and 30 Sep 2023 915,560,382; 31 Dec 2023
          905,560,000; 31 Mar 2024 789,368,450; 30 Jun 2024 400,000,000; 30 Sep 2024 300,000,000 (same at 31 Dec 2024,
          31 Mar 2025); 30 Jun 2025 280,000,000; 30 Sep 2025 238,212,764; 31 Dec 2025 227,917,808 (value $61.96B =
          [BRK-2025]); unchanged at 31 Mar, 30 Jun, 30 Sep 2026 (30 Sep 2026 value $75.90B; filed 16 Nov 2026).
  [CNBC10] CNBC transcript, "Warren Buffett's $200B Berkshire Blunder and the Valuable Lesson He Learned" (Becky
          Quick, Squawk Box, 18 Oct 2010), cnbc.com/id/39724884. READ (via a page-reading tool, verbatim lines):
          "The— the dumbest stock I ever bought— was— drum roll here— Berkshire Hathaway."; "Berkshire would be worth
          twice as much as it is now."; "Yeah. This is $200 billion."; "it was a terrible mistake".
  [CNBC26] CNBC, "Warren Buffett, the billionaire sage of investing, dies at age 96" (Marty Steinberg, 1 Dec 2026).
          READ. Berkshire "closed Tuesday worth $1.2 trillion"; "In August 2024, Berkshire became the first
          nontechnology company to top a $1 trillion market capitalization."; he "stepped down as CEO at the end of
          2025"; "After Buffett pledged in 2006 to give away 99% of his fortune to charity, he donated more than $60
          billion"; co-founded the Giving Pledge in 2010 with Bill and Melinda Gates.
  [REU24] Reuters (Jonathan Stempel, 28 Aug 2024), syndicated on investing.com. READ. "Berkshire Hathaway's market
          value closed above $1 trillion for the first time on Wednesday"; Class A "closed up 0.7% at $696,502.02";
          based on 553,234 Class A and 1,325,192,508 Class B shares outstanding at 23 Jul 2024. CNBC (Yun Li, 28 Aug
          2024, READ): "the first U.S. company outside of tech" to reach $1 trillion.
  [REU26] Reuters (Jonathan Stempel, 2 Jan 2026) in Insurance Journal, "Berkshire Falls on Buffett's Last Day as CEO,
          Gained 6,100,000% Over 60 Years". READ. Class A "to $754,800 on Dec. 31" (2025); Class B $502.65; the S&P 500
          "outperformed in 2025 and over the last decade".
  [247W] 24/7 Wall St (Omor Ibne Ehsan, 21 Dec 2026). SECOND (minor outlet). "The A shares closed at $863,236.63 on
          December 18 and are up 14.4% this year."; "market value of $1.22 trillion". Same close in [SA].
  [SA] stockanalysis.com BRK.A price history (read 28 Dec 2026). SECOND (data aggregator). Closes: 1 Dec 2026
          $859,800.02; 18 Dec 2026 $863,236.63; 24 Dec 2026 $882,000.00 (another aggregator shows $881,100: unresolved).
  [GP10] Giving Pledge, Warren Buffett's pledge letter (2010), givingpledge.org/pledger?pledgerId=177. READ. "More
          than 99% of my wealth will go to philanthropy during my lifetime or at death."; "the ovarian lottery".
  [CNBC17] CNBC Make It (Kathleen Elkins, 9 May 2017) quoting HBO's documentary "Becoming Warren Buffett" (2017).
          SECOND: "Rule number one: Never lose money," ... "Rule number two: Never forget rule number one." (He credits
          the two rules to Ben Graham there.) No primary text found; [BRK-2023] gives the primary-source version.
  [MSNBC08] msnbc.com news services (17 Oct 2008) on Buffett's NYT op-ed "Buy American. I Am." (16 Oct 2008 online,
          17 Oct print). SECOND: "Be fearful when others are greedy, and be greedy when others are fearful." The op-ed
          said his personal account had previously held only US government bonds ([BRK-PR-1201-26] tribute agrees).
  [OBIT] CBS News, NPR, Bloomberg, Forbes, NBC News (1-3 Dec 2026), via search results. SECOND, corroboration only.
  [PTI26] PTI via The Week (24 Dec 2026). READ: the rupee closed "at 93.01 against the greenback".
  [FILM082] callback only, copied from pipeline/specs/032_buffett_after_50.py (Forbes): $250M net worth at 52 (1982).
  [FILM150] callback only: Coca-Cola $1.3B cost, $704M dividend in 2022 ([BRK-2022], READ again today).
"""

# ===================================================================================================================
# ======================= THE MODEL BLOCK: pipeline/specs/L031_buffett_research.py lines 188-680, VERBATIM =================
# ======================= (do not edit; later stages add their own blocks after the FILM BLOCK) ====================
# ===================================================================================================================
import math

M, B, T_ = 1e6, 1e9, 1e12

# ================================================================ 1. the mill  [BRK-2014] unless noted
TENDER_LETTER_DATE = "6 May 1964"
TENDER_PRICE = 11.375                    # "$11.375 per share" offered by Seabury Stanton's Berkshire
TENDER_SHARES = 225_000
HANDSHAKE_PRICE = 11.50                  # Buffett's answer; Stanton: "Fine, we have a deal."
SHARES_MAY_1964 = 1_583_680
BPL_STAKE_1964 = 0.07                    # "About 7%"
FIRST_BUY = "December 1962"
FIRST_BUY_PRICE = 7.50                   # "The stock was then selling for $7.50"
WORKING_CAPITAL_PS_1962, BOOK_PS_1962 = 10.25, 20.20
BPL_SHARES_APR1965, SHARES_APR1965 = 392_633, 1_017_547
CONTROL = "early May 1965"               # "at an early-May board meeting we formally took control"
BPL_CAPITAL_IN_BRK = 0.25                # "more than 25% of BPL's capital"
MERGER_1955 = dict(plants=14, employees=10_000)
LOSS_YEARS_AFTER_MERGER, NET_WORTH_SHRINK = 7, 0.37     # "seven years ... net worth shrunk by 37%"
PLANTS_CLOSED_BY_1962 = 9
NET_WORTH_1955, NET_WORTH_FY1964, BANK_DEBT_1964 = 55 * M, 22 * M, 2.5 * M
STRUGGLE_YEARS = 18                      # "During the 18 years following 1966"
TEXTILE_CLOSED = 1985                    # "In 1985, I finally threw in the towel and closed the operation."
WAUMBEC_BOUGHT = 1975                    # "another New England textile company" - "a disaster"
TENDER_RETURN_IF_SOLD = 0.40             # "about 40%" a year for BPL had it taken $11.375
BORN, CONTROL_YEAR, DIED = 1930, 1965, "1 Dec 2026"     # [BRK-PR-1201-26]; born 30 Aug 1930 ([FILM082])
AGE_AT_CONTROL, AGE_AT_DEATH = 34, 96    # [BRK-PR-0918-26] "at the age of 34"; [BRK-PR-1201-26] "age of 96"

# mistakes, in his words (exact)
Q_STUPID = "That was a monumentally stupid decision."                                   # [BRK-2014]
Q_CIGAR = ("Buying the stock at that price was like picking up a discarded cigar butt that had one puff "
           "remaining in it.")                                                          # [BRK-2014]
Q_DOG = "I became the dog who caught the car."                                          # [BRK-2014]
Q_EIGHTH = "after all, what was an eighth of a point to either of us?"                  # [BRK-2014]
Q_MISTAKE_2024 = ("Sixty years ago, present management took control of Berkshire. That move was a mistake – my "
                  "mistake – and one that plagued us for two decades.")                  # [BRK-2024]
Q_DUMBEST_TRANSCRIPT = "The— the dumbest stock I ever bought— was— drum roll here— Berkshire Hathaway."  # [CNBC10]
Q_DUMBEST_CLEAN = "The dumbest stock I ever bought was, drum roll here, Berkshire Hathaway."   # same words, stutters removed
Q_200B = "This is $200 billion."                                                        # [CNBC10], 18 Oct 2010
MISTAKE_2010 = 200 * B          # his 2010 estimate: had the money gone into insurance, Berkshire "would be worth twice as much"
BRK_MARKET_VALUE_OCT2010 = 205.6 * B   # SECOND (CNBC article via search snippet): "current market value ($205.6 billion)"
NICO_FOR_BRK_COST = 100 * B     # [BRK-2014] buying NICO for Berkshire not BPL "diverted $100 billion or so" (a different mistake)

# taxes and the one dividend [BRK-2024] - the payoff of "dying mill"
TAX_1965 = 0                    # "did not pay a dime of income tax" (1965)
TAX_2024 = 26.8 * B             # four payments to the IRS in 2024; a US record for any company
TAX_2024_SHARE_OF_US = 0.05     # "about 5% of what all of corporate America paid"
TAX_CUMULATIVE = 101 * B        # "more than $101 billion ... and counting"
CHECK, CHECK_EVERY_MIN, DAYS_2024 = 1 * M, 20, 366   # Buffett's picture: a $1M check every 20 minutes, all of 2024
ONE_DIVIDEND = dict(date="3 Jan 1967", per_share=0.10, total=101_755)

# ================================================================ 2. the engine: insurance float
NICO_YEAR, NICO_PRICE = 1967, 8.6 * M          # [BRK-2014] [BRK-2021] National Indemnity + National Fire & Marine
NICO_DEAL_MINUTES = 15                         # "Fifteen minutes later, we had a deal."
NICO_GAAP_NET_WORTH_2014 = 111 * B             # [BRK-2014]
FLOAT = {   # $ at year end; 1967 = $19M incl. a small life-insurance sum [BRK-2021] (P/C only: $16M [BRK-2009])
    1967: 19 * M, 1970: 39 * M, 1980: 237 * M, 1990: 1_632 * M, 2000: 27_871 * M, 2009: 62 * B,
    2010: 65_832 * M, 2014: 83_921 * M, 2015: 88 * B, 2018: 123 * B, 2019: 129 * B, 2020: 138 * B,
    2021: 147 * B, 2022: 164 * B, 2023: 169 * B, 2024: 171 * B, 2025: 176 * B,
}
FLOAT_SRC = {1967: "[BRK-2021]", 1970: "[BRK-2014]", 1980: "[BRK-2014]", 1990: "[BRK-2014]", 2000: "[BRK-2014]",
             2009: "[BRK-2009]", 2010: "[BRK-2014]", 2014: "[BRK-2014]", 2015: "[BRK-2025]", 2018: "[BRK-AR23]",
             2019: "[BRK-AR24]", 2020: "[BRK-2020]", 2021: "[BRK-2021]", 2022: "[BRK-2022]", 2023: "[BRK-AR23]",
             2024: "[BRK-2024]", 2025: "[BRK-2025]"}
FLOAT_1967_PC_ONLY = 16 * M                    # [BRK-2009]
FLOAT_SEP2026 = 178.5 * B                      # [BRK-Q3-26] approximately
UNDERWRITING_PROFIT_20Y = 32 * B               # [BRK-2024] after tax, "about 3.3 cents per dollar of sales"
Q_FLOAT_ABEL = ("our insurance float – the capital we hold to pay future losses and, in the meantime, invest for "
                "Berkshire's benefit")                                                 # [BRK-2025]
Q_FLOAT_2021 = "money we hold and can invest but that does not belong to us"            # [BRK-2021]
Q_FLOAT_COST = "So far, this float has cost us less than nothing."                      # [BRK-2021]
# GEICO [BRK-1995] [BRK-1996] [BRK-2014]
GEICO_1951 = dict(shares=350, cost=10_282, value_yearend=13_125, share_of_net_worth=0.65)   # "more than 65%"
GEICO_SOLD_1952, GEICO_WORTH_20Y_LATER = 15_259, 1.3 * M
GEICO_BRK_BY_1980, GEICO_STAKE_1980 = 45.7 * M, 0.333
GEICO_STAKE_1995, GEICO_HALF_PRICE = 0.51, 2.3 * B      # 51% at YE1995 [BRK-1996]; "$2.3 billion for the half"
GEICO_WHOLLY_OWNED = "2 Jan 1996"
# Ajit Jain [BRK-2016] [BRK-PR-1110-25] [BRK-2025]
AJIT_JOINED = 1986
Q_AJIT = "If there were ever to be another Ajit and you could swap me for him, don't hesitate. Make the trade!"

# ================================================================ 3. the record  [BRK-2025] (per-share market value vs S&P 500 incl. dividends)
TABLE = {1965: (49.5, 10.0), 1966: (-3.4, -11.7), 1967: (13.3, 30.9), 1968: (77.8, 11.0), 1969: (19.4, -8.4),
         1970: (-4.6, 3.9), 1971: (80.5, 14.6), 1972: (8.1, 18.9), 1973: (-2.5, -14.8), 1974: (-48.7, -26.4),
         1975: (2.5, 37.2), 1976: (129.3, 23.6), 1977: (46.8, -7.4), 1978: (14.5, 6.4), 1979: (102.5, 18.2),
         1980: (32.8, 32.3), 1981: (31.8, -5.0), 1982: (38.4, 21.4), 1983: (69.0, 22.4), 1984: (-2.7, 6.1),
         1985: (93.7, 31.6), 1986: (14.2, 18.6), 1987: (4.6, 5.1), 1988: (59.3, 16.6), 1989: (84.6, 31.7),
         1990: (-23.1, -3.1), 1991: (35.6, 30.5), 1992: (29.8, 7.6), 1993: (38.9, 10.1), 1994: (25.0, 1.3),
         1995: (57.4, 37.6), 1996: (6.2, 23.0), 1997: (34.9, 33.4), 1998: (52.2, 28.6), 1999: (-19.9, 21.0),
         2000: (26.6, -9.1), 2001: (6.5, -11.9), 2002: (-3.8, -22.1), 2003: (15.8, 28.7), 2004: (4.3, 10.9),
         2005: (0.8, 4.9), 2006: (24.1, 15.8), 2007: (28.7, 5.5), 2008: (-31.8, -37.0), 2009: (2.7, 26.5),
         2010: (21.4, 15.1), 2011: (-4.7, 2.1), 2012: (16.8, 16.0), 2013: (32.7, 32.4), 2014: (27.0, 13.7),
         2015: (-12.5, 1.4), 2016: (23.4, 12.0), 2017: (21.9, 21.8), 2018: (2.8, -4.4), 2019: (11.0, 31.5),
         2020: (2.4, 18.4), 2021: (29.6, 28.7), 2022: (4.0, -18.1), 2023: (15.8, 26.3), 2024: (25.5, 25.0),
         2025: (10.9, 17.9)}
TABLE_YEARS = 61.25                     # 1965 and 1966 = years to 30 Sep; 1967 = 15 months -> 30 Sep 1964 to 31 Dec 2025
CAGR_BRK, CAGR_SP = 0.197, 0.105        # "Compounded Annual Gain - 1965-2025"
OVERALL_BRK_PCT, OVERALL_SP_PCT = 6_099_294, 46_061      # "Overall Gain - 1964-2025", in %
PREV_LETTER = dict(cagr=(0.199, 0.104), overall_pct=(5_502_284, 39_054), through=2024)   # [BRK-2024]

# Class A share price at dates. Class B shares were first sold in 1996 at 1/30 of an A ([BRK-1996], READ); now 1/1,500
# ([BRK-Q3-26]). The A share carries the original per-share record of the table.
PRICE = {
    "Dec 1962": (7.50, "READ [BRK-2014] 'then selling for $7.50' (BPL's first purchase)"),
    "May 1964 offer": (11.375, "READ [BRK-2014] Stanton's tender price"),
    "28 Aug 2024": (696_502.02, "READ [REU24] close; first close above $1 trillion market value"),
    "31 Dec 2025": (754_800.00, "READ [REU26] close, Buffett's last day as CEO"),
    "1 Dec 2026": (859_800.02, "SECOND [SA] close on the day his death was announced"),
    "18 Dec 2026": (863_236.63, "SECOND [247W] + [SA] agree; 'up 14.4% this year'"),
    "24 Dec 2026": (882_000.00, "SECOND [SA]; another aggregator shows $881,100 - do not show to the dollar"),
}
LATEST_CLOSE_DATE = "18 Dec 2026"       # the latest close seen in two sources that agree
A_SHARES_JUL2024, B_SHARES_JUL2024 = 553_234, 1_325_192_508      # [REU24]
A_EQUIV_SEP2026 = 1_418_900                                      # [BRK-Q3-26]
MARKET_CAP_REPORTED = {"28 Aug 2024": (1 * T_, "[REU24] 'closed above $1 trillion'"),
                       "1 Dec 2026": (1.2 * T_, "[CNBC26] 'closed Tuesday worth $1.2 trillion'"),
                       "18 Dec 2026": (1.22 * T_, "[247W] SECOND")}
SHAREHOLDERS_EQUITY_SEP2026 = 761.4 * B                          # [BRK-Q3-26]
EMPLOYEES_2025 = 400_000                                         # [BRK-2025] "nearly 400,000"
OPERATING_EARNINGS_2025 = 44.5 * B                               # [BRK-2025]

# ================================================================ 4. the big buys
SEES = dict(year=1972, price=25 * M, asking=30 * M, pretax_at_buy=4 * M, net_tangible=8 * M,
            pretax_2007=82 * M, sales_2007=383 * M, cum_pretax_2007=1.35 * B, reinvested_2007=32 * M,
            cum_pretax_2014=1.9 * B, added_2014=40 * M, lbs_1972=16 * M, lbs_2007=31 * M)
# [BRK-2014] (price, asking, ~$4M pre-tax, $8M net tangible, $1.9B / $40M); [BRK-2007] (2007 figures, $1.35B / $32M).
# Bought by Blue Chip Stamps, a company Buffett, Munger and Berkshire controlled, later merged into Berkshire.
COKE = dict(shares_1988=14_172_500, cost_1988=592.54 * M, shares_1989=23_350_000, cost_1989=1_023.92 * M,
            completed="Aug 1994", total_cost=1.3 * B, cost_2025=1_299 * M, value_2025=27_964 * M,
            div_1994=75 * M, div_2022=704 * M, div_2025=816 * M, stake_2025=0.093)
# [BRK-1988] [BRK-1989] [BRK-2022] [BRK-2025]. Callback only (Short 150 covered it).
BNSF = dict(announced="3 Nov 2009", closed="12 Feb 2010", deal_value=44 * B, debt=10 * B, investment=34 * B,
            per_share=100, pct_bought=0.774, equity_value=34.5 * B, div_2025=4.4 * B, div_avg5=4.1 * B,
            op_cash_2025=8.1 * B)
# [BRK-BNSF] [BRK-2025]
APPLE = dict(start="late 2016", bn_shares_by="early July 2018",
             ye2016=(61_242_652, 6_747 * M, None), ye2017=(166_713_209, 20_961 * M, 28_213 * M),
             ye2018=(255_300_329, 36_044 * M, 40_271 * M),            # pre-split shares (x4 = [BRK-2020]'s 'split-adjusted' >1bn)
             ye2020=(907_559_761, 31_089 * M, 120_424 * M), ye2021=(907_559_761, 31_089 * M, 161_155 * M),
             value_ye2022=119.0 * B, value_ye2023=174.3 * B,
             ye2025=(227_917_808, 6_255 * M, 61_962 * M), div_2021=785 * M, div_2025=280 * M, stake_2025=0.016)
# [BRK-2016] [BRK-2017] [BRK-2018] [BRK-2020] [BRK-2021] [BRK-AR23] [BRK-2025]; share count ye2025 from [SEC-13F]
APPLE_13F = {"2018-06-30": 251_955_877 * 4, "2023-09-30": 915_560_382, "2023-12-31": 905_560_000,
             "2024-03-31": 789_368_450, "2024-06-30": 400_000_000, "2024-09-30": 300_000_000,
             "2024-12-31": 300_000_000, "2025-06-30": 280_000_000, "2025-09-30": 238_212_764,
             "2025-12-31": 227_917_808, "2026-09-30": 227_917_808}       # [SEC-13F] (2018 figure split-adjusted x4)
APPLE_VALUE_SEP2026 = 75_901_188_420                                     # [SEC-13F]
EQUITY_SALES = {2023: 40.6 * B, 2024: 143.4 * B, 2025: 30.7 * B}         # [BRK-AR25] all stocks, not Apple alone

# ================================================================ 5. rules in his own words (exact; see tags)
QUOTES = {
    "fearful_1986": ("we simply attempt to be fearful when others are greedy and to be greedy only when others are "
                     "fearful.", "[BRK-1986] letter, 27 Feb 1987 (READ)"),
    "fearful_2008": ("Be fearful when others are greedy, and be greedy when others are fearful.",
                     "NYT op-ed 'Buy American. I Am.', 16/17 Oct 2008, via [MSNBC08] (SECOND)"),
    "index_2013": ("Put 10% of the cash in short-term government bonds and 90% in a very low-cost S&P 500 index "
                   "fund.", "[BRK-2013] letter, 28 Feb 2014 (READ) - instructions for his wife's trust in his will"),
    "index_1996": ("Most investors, both institutional and individual, will find that the best way to own common "
                   "stocks is through an index fund that charges minimal fees.", "[BRK-1996] (READ)"),
    "index_2013b": ("A low-cost S&P 500 index fund will achieve this goal.", "[BRK-2013] (READ)"),
    "ten_years": ("If you aren't willing to own a stock for ten years, don't even think about owning it for ten "
                  "minutes.", "[BRK-1996] (READ)"),
    "circle": ("You only have to be able to evaluate companies within your circle of competence. The size of that "
               "circle is not very important; knowing its boundaries, however, is vital.", "[BRK-1996] (READ)"),
    "forever": ("our favorite holding period is forever.", "[BRK-1988] (READ)"),
    "wonderful": ("It's far better to buy a wonderful company at a fair price than a fair company at a wonderful "
                  "price.", "[BRK-1989] (READ)"),
    "rule_1": ("Rule number one: Never lose money. Rule number two: Never forget rule number one.",
               "HBO 'Becoming Warren Buffett' (2017) via [CNBC17] (SECOND; he credits Ben Graham)"),
    "permanent_loss": ("One investment rule at Berkshire has not and will not change: Never risk permanent loss of "
                       "capital.", "[BRK-2023] letter, 24 Feb 2024 (READ) - prefer this to 'Rule No. 1'"),
    "fees": ("Performance comes, performance goes. Fees never falter.", "[BRK-2017] (READ)"),
    "size": ("a decade or two from now, there will be many companies that have done better than Berkshire; our size "
             "takes its toll.", "[BRK-PR-1110-25] (READ)"),
    "drops": ("Our stock price will move capriciously, occasionally falling 50% or so as has happened three times in "
              "60 years under present management.", "[BRK-PR-1110-25] (READ)"),
    "abel_scale": ("At Berkshire's scale, the math of compounding works against us", "[BRK-2025] Greg Abel (READ)"),
    "going_quiet": ("As the British would say, I'm \"going quiet.\"", "[BRK-PR-1110-25] (READ)"),
    "obituary": ("Decide what you would like your obituary to say and live the life to deserve it.",
                 "[BRK-PR-1110-25] (READ)"),
    "kindness_2026": ("Last Thanksgiving I wrote that kindness is costless but also priceless. A year later, I would "
                      "only add that it compounds, and at a better rate than anything Charlie and I ever bought.",
                      "[BRK-PR-1116-26], 16 Nov 2026, his last Thanksgiving message (READ)"),
    "father_time": ("Father Time always wins.", "[BRK-PR-0918-26] (READ)"),
    "pledge": ("More than 99% of my wealth will go to philanthropy during my lifetime or at death.", "[GP10] (READ)"),
    "bnsf": ("it's an all-in wager on the economic future of the United States", "[BRK-BNSF] 3 Nov 2009 (READ)"),
    "sees_rabbits": ("(Envision rabbits breeding.)", "[BRK-2014] (READ)"),
}
BET = dict(made="19 Dec 2007", years="2008-2017", prize=1 * M, outlay=318_250, payout=2_222_279,
           sp_final=1.258, sp_annual=0.085, fees="about 2.5% of assets a year",
           funds_final={"A": 0.217, "B": 0.423, "C": 0.877, "D": 0.028, "E": 0.270},
           funds_annual={"A": 0.020, "B": 0.036, "C": 0.065, "D": 0.003, "E": 0.024})     # [BRK-2017]; D = 9 years

# ================================================================ 6. succession, cash, giving
SUCCESSION = [("3 May 2025", "At the meeting Q&A, Buffett says he will recommend Greg Abel as CEO", "[BRK-PR-0505-25]"),
              ("4 May 2025", "Board votes unanimously: Abel President and CEO from 1 Jan 2026; Buffett stays Chairman", "[BRK-PR-0505-25]"),
              ("10 Nov 2025", "Thanksgiving letter: he will stop writing the annual letter - 'going quiet'", "[BRK-PR-1110-25]"),
              ("31 Dec 2025", "Last day as CEO; Class A closes at $754,800", "[REU26]"),
              ("1 Jan 2026", "Greg Abel becomes CEO", "[BRK-PR-0505-25] [BRK-2025]"),
              ("28 Feb 2026", "Abel's first annual letter", "[BRK-2025]"),
              ("18 Sep 2026", "Buffett becomes Chairman Emeritus; Howard G. Buffett Chairman", "[BRK-PR-0918-26]"),
              ("16 Nov 2026", "Last Thanksgiving message and gift (9,225,000 B shares)", "[BRK-PR-1116-26]"),
              ("1 Dec 2026", "Berkshire announces his death, at 96", "[BRK-PR-1201-26]")]
CASH_SEP2026 = dict(cash_ins=36_034 * M, tbills=336_735 * M, cash_rail=4_666 * M, tbill_payable=20_489 * M,
                    net_reported=352.3 * B)              # [BRK-Q3-26]
CASH_FEB2026_WORDS = "exceed $370 billion"               # [BRK-2025] "cash and U.S. Treasury holdings"
EQUITIES_SEP2026 = 335_515 * M                           # [BRK-Q3-26] equity securities at fair value
BUYBACKS_9M_2026 = 14.4 * B                              # [BRK-Q3-26]
PLEDGE_SHARE, PLEDGE_YEAR, PLEDGE_2006 = 0.99, 2010, 2006     # [GP10]; [CNBC26]
DONATED_SINCE_2006 = 60 * B                              # [CNBC26] "more than $60 billion" (value when given)
HOLDINGS_NOV2026 = dict(a=182_140, b=1_162)              # [BRK-PR-1116-26]; all to go to four family foundations
GIFT_NOV2026_B = 9_225_000                               # [BRK-PR-1116-26]
USD_INR = (93.01, "24 Dec 2026", "[PTI26]")              # rupees per dollar, PTI close

# callbacks (brief only; already told in Shorts 082 and 150)
FORBES_1982_WORTH, FORBES_1982_AGE = 250 * M, 52         # [FILM082] (Forbes 400, 1982)

# ================================================================ derived values (computed, then asserted)
eighth = HANDSHAKE_PRICE - TENDER_PRICE                                   # $0.125 a share
stake_apr1965 = BPL_SHARES_APR1965 / SHARES_APR1965
tender_vs_cost = TENDER_PRICE / 1.5                                       # "50% above the cost" -> ~$7.58
mult_brk = 1 + OVERALL_BRK_PCT / 100
mult_sp = 1 + OVERALL_SP_PCT / 100
base_price_1964 = PRICE["31 Dec 2025"][0] / mult_brk                      # implied 30 Sep 1964 price
price_fy1965 = base_price_1964 * (1 + TABLE[1965][0] / 100)               # implied 30 Sep 1965 price
end2024_close_implied = base_price_1964 * (1 + PREV_LETTER["overall_pct"][0] / 100)
cagr_brk_calc = mult_brk ** (1 / TABLE_YEARS) - 1
cagr_sp_calc = mult_sp ** (1 / TABLE_YEARS) - 1
prod = lambda yrs, i: math.prod(1 + TABLE[y][i] / 100 for y in yrs)
prod_brk, prod_sp = prod(TABLE, 0), prod(TABLE, 1)
thousand_brk, thousand_sp = 1_000 * mult_brk, 1_000 * mult_sp             # $1,000 at the start of the record
thousand_ratio = thousand_brk / thousand_sp


def cagr(a, b, i):
    yrs = range(a, b + 1)
    return prod(yrs, i) ** (1 / len(yrs)) - 1


decade_brk, decade_sp = cagr(2016, 2025, 0), cagr(2016, 2025, 1)
decade_mult_brk, decade_mult_sp = prod(range(2016, 2026), 0), prod(range(2016, 2026), 1)
first30_brk, first30_sp = cagr(1965, 1994, 0), cagr(1965, 1994, 1)        # 30 table rows (1967 = 15 months)
last30_brk, last30_sp = cagr(1996, 2025, 0), cagr(1996, 2025, 1)
years_beat = sum(1 for y in TABLE if TABLE[y][0] > TABLE[y][1])
worst = sorted((v[0], y) for y, v in TABLE.items())[:3]
price_mult_1962 = PRICE[LATEST_CLOSE_DATE][0] / FIRST_BUY_PRICE
price_mult_1965 = PRICE["31 Dec 2025"][0] / price_fy1965
mcap_aug2024 = (A_SHARES_JUL2024 + B_SHARES_JUL2024 / 1_500) * PRICE["28 Aug 2024"][0]
mcap_latest = A_EQUIV_SEP2026 * PRICE[LATEST_CLOSE_DATE][0]               # Sep 30 share count x 18 Dec close
mcap_dec1 = A_EQUIV_SEP2026 * PRICE["1 Dec 2026"][0]
ytd_2026 = PRICE[LATEST_CLOSE_DATE][0] / PRICE["31 Dec 2025"][0] - 1
equity_mult = SHAREHOLDERS_EQUITY_SEP2026 / NET_WORTH_FY1964
float_mult = FLOAT[2025] / FLOAT[1967]
float_vs_nico = FLOAT[2025] / NICO_PRICE
float_2000_2025 = FLOAT[2025] / FLOAT[2000]
sees_mult = SEES["cum_pretax_2014"] / SEES["price"]
coke_div_on_cost = COKE["div_2025"] / COKE["cost_2025"]
coke_value_mult = COKE["value_2025"] / COKE["cost_2025"]
bnsf_div_on_equity = BNSF["div_2025"] / BNSF["equity_value"]
apple_peak_mult = APPLE["value_ye2023"] / APPLE["ye2018"][1]               # end-2023 value / cost at end-2018
apple_sold_2324 = 1 - APPLE_13F["2024-09-30"] / APPLE_13F["2023-09-30"]
apple_sold_since_peak = 1 - APPLE_13F["2026-09-30"] / APPLE_13F["2023-09-30"]
checks_2024 = DAYS_2024 * 24 * 60 / CHECK_EVERY_MIN * CHECK
bet_sp_end = 1_000_000 * (1 + BET["sp_final"])                           # $1M in the index fund -> $2.258M
bet_funds_avg_final = sum(BET["funds_final"].values()) / 5
bet_funds_end = 1_000_000 * (1 + bet_funds_avg_final)
bet_best_end = 1_000_000 * (1 + max(BET["funds_final"].values()))
cash_gross = CASH_SEP2026["cash_ins"] + CASH_SEP2026["tbills"] + CASH_SEP2026["cash_rail"]
cash_net_ins = CASH_SEP2026["cash_ins"] + CASH_SEP2026["tbills"] - CASH_SEP2026["tbill_payable"]
cash_share_of_mcap = CASH_SEP2026["net_reported"] / mcap_latest
holdings_value = (HOLDINGS_NOV2026["a"] + HOLDINGS_NOV2026["b"] / 1_500) * PRICE[LATEST_CLOSE_DATE][0]
a_share_inr = PRICE[LATEST_CLOSE_DATE][0] * USD_INR[0]
cash_inr = CASH_SEP2026["net_reported"] * USD_INR[0]

PRICE_DERIVED = {"30 Sep 1964": base_price_1964,      # table base implied by [BRK-2025] x [REU26] (and [BRK-2024])
                 "30 Sep 1965": price_fy1965,         # + the 1965 row (49.5%)
                 "31 Dec 2024": end2024_close_implied}

# true-scale pictures for the designer (exact values; ratios say whether a linear drawing is possible)
TRUE_SCALE = {
    "$1,000 at the start of the record (1965-2025)": dict(berkshire=thousand_brk, sp500=thousand_sp,
                                                          ratio=thousand_ratio, linear_ok=True),
    "share price $7.50 (Dec 1962) vs 18 Dec 2026 close": dict(a=FIRST_BUY_PRICE, b=PRICE[LATEST_CLOSE_DATE][0],
                                                              ratio=price_mult_1962, linear_ok=False),
    "float 1967 -> 2025 (ladder)": dict(points={y: FLOAT[y] for y in (1967, 1970, 1980, 1990, 2000, 2010, 2025)},
                                        ratio=float_mult, linear_ok=False),
    "See's: price vs pre-tax earnings to 2014 vs added investment": dict(price=SEES["price"],
                                                                         earned=SEES["cum_pretax_2014"],
                                                                         added=SEES["added_2014"], ratio=sees_mult,
                                                                         linear_ok=True),
    "Coca-Cola: cost vs one year's dividend (2025) vs value": dict(cost=COKE["cost_2025"], div=COKE["div_2025"],
                                                                   value=COKE["value_2025"], linear_ok=True),
    "The bet: $1M each way, 2008-2017": dict(index=bet_sp_end, funds_avg=bet_funds_end, best_fund=bet_best_end,
                                            worst_fund=1_000_000 * (1 + min(BET["funds_final"].values())),
                                            linear_ok=True),
    "Income tax: 1965 vs 2024": dict(y1965=TAX_1965, y2024=TAX_2024, checks_of_1m=round(checks_2024 / CHECK),
                                     linear_ok=True),
    "Net worth 1964 vs shareholders' equity Sep 2026": dict(a=NET_WORTH_FY1964, b=SHAREHOLDERS_EQUITY_SEP2026,
                                                            ratio=equity_mult, linear_ok=False),
    "Workers 1955 vs 2025": dict(a=MERGER_1955["employees"], b=EMPLOYEES_2025, ratio=40, linear_ok=True),
    "Apple shares (13F)": dict(points=APPLE_13F, linear_ok=True),
    "Yearly bars 1965-2025": dict(rows=TABLE, linear_ok=True),
}
# linear_ok=False: the ratio is too big for one frame; use a labelled log axis, or a camera pull-back in steps.

# ================================================================ asserts: sources agree with each other
assert abs(base_price_1964 - 12.375) < 0.001                  # table base = $12.375 (30 Sep 1964), from two letters:
assert abs(end2024_close_implied - 680_920) < 1               # end-2024 close implied by the 2024 letter = $680,920
assert abs(price_fy1965 - 18.50) < 0.01                       # "about $18.50 a share" at 30 Sep 1965 (DERIVED)
assert EMPLOYEES_2025 / MERGER_1955["employees"] == 40          # 10,000 (1955) -> nearly 400,000 (2025): "about 40 times"
assert abs(cagr_brk_calc - CAGR_BRK) < 0.0005 and abs(cagr_sp_calc - CAGR_SP) < 0.0005   # 19.7% / 10.5% over 61.25 yrs
assert abs(prod_brk / mult_brk - 1) < 0.002 and abs(prod_sp / mult_sp - 1) < 0.02        # yearly rows compound to the totals
assert len(TABLE) == 61 and min(TABLE) == 1965 and max(TABLE) == 2025
assert abs(tender_vs_cost - 7.58) < 0.01 and FIRST_BUY_PRICE < tender_vs_cost < 7.6       # "$7.50" vs cost ~$7.58
assert abs(eighth - 0.125) < 1e-12                            # "an eighth of a point" = 12.5 cents a share
assert 0.385 < stake_apr1965 < 0.387                          # BPL held 38.6% when it took control
assert AGE_AT_CONTROL == CONTROL_YEAR - BORN - 1              # May 1965, before his 30 Aug birthday
assert FLOAT_1967_PC_ONLY < FLOAT[1967]                       # $16M (P/C) vs $19M (incl. life) - use $19M with [BRK-2021]
assert 8_000 < FLOAT[2022] / FLOAT[1967] < 9_000             # [BRK-2022] "8,000-fold" (164,000 / 19 = 8,632)
assert abs(mcap_aug2024 / T_ - 1.0007) < 0.001                # Reuters' share count x close = $1.0007 trillion
assert 1.21 * T_ < mcap_latest < 1.23 * T_                    # "about $1.2 trillion" (18 Dec 2026; [247W] $1.22T)
assert 1.21 * T_ < mcap_dec1 < 1.23 * T_                      # 1 Dec 2026: CNBC "$1.2 trillion"
assert abs(ytd_2026 - 0.144) < 0.001                          # [247W] "up 14.4% this year"
assert abs(cash_net_ins - CASH_SEP2026["net_reported"]) < 0.1 * B       # 36,034 + 336,735 - 20,489 = $352.3B
assert checks_2024 < TAX_2024                                 # 26,352 checks of $1M = $26.35B < $26.8B: "still short"
assert abs(SEES["cum_pretax_2014"] - 1.9 * B) < 1 and abs(SEES["price"] - 25 * M) < 1
assert abs(BNSF["deal_value"] - BNSF["debt"] - BNSF["investment"]) < 1  # $44B = $34B equity + $10B debt
assert APPLE_13F["2018-06-30"] > 1 * B                        # "slightly more than one billion Apple shares" by July 2018
assert abs(COKE["total_cost"] - COKE["cost_2025"]) < 2 * M    # $1.3B then = $1,299M cost basis now

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert round(CAGR_BRK * 100, 1) == 19.7 and round(CAGR_SP * 100, 1) == 10.5   # "19.7% a year vs 10.5%" (1965-2025)
assert 6_000_000 < OVERALL_BRK_PCT < 6_100_000                 # "about six million percent" (6,099,294%)
assert 46_000 < OVERALL_SP_PCT < 46_100                        # "about forty-six thousand percent"
assert 60.9 * M < thousand_brk < 61.0 * M                      # $1,000 -> "about $61 million" (Berkshire)
assert 461_000 < thousand_sp < 462_000                         # $1,000 -> "about $462,000" (S&P 500 with dividends)
assert 132 < thousand_ratio < 133                              # "about 132 times as much"
assert 115_000 < price_mult_1962 < 115_200                     # $7.50 (1962) -> $863,237 (18 Dec 2026): "115,000 times"
assert 40_700 < price_mult_1965 < 40_900                       # $18.50 (1965) -> $754,800 (2025): ~40,800x
assert 34_000 < equity_mult < 35_000                           # net worth $22M (1964) -> equity $761B (Sep 2026)
assert 9_200 < float_mult < 9_300                              # float $19M (1967) -> $176B (2025): "over 9,000 times"
assert 20_000 < float_vs_nico < 20_500                         # a $8.6M purchase; float now 20,000x the price
assert 6.3 < float_2000_2025 < 6.4                             # $27.9B (2000) -> $176B (2025)
assert 76 == round(sees_mult)                                  # See's: $25M -> $1.9B pre-tax by 2014 = 76 times the price
assert 0.62 < coke_div_on_cost < 0.63                          # 2025 dividend $816M = 63% of the $1.3B cost, every year
assert 21 < coke_value_mult < 22                               # value $28.0B = 21x the cost (end-2025)
assert 0.127 < bnsf_div_on_equity < 0.128                      # BNSF 2025 dividend = 12.8% of the $34.5B equity price
assert 4.8 < apple_peak_mult < 4.9                             # $36.0B cost (end-2018) -> $174.3B value (end-2023)
assert 0.67 < apple_sold_2324 < 0.68                           # sold about two-thirds of the shares, Sep 2023 -> Sep 2024
assert 0.75 < apple_sold_since_peak < 0.76                     # about three-quarters sold by Sep 2026 vs 2023
assert abs(bet_sp_end - 2_258_000) < 1                         # $1M in the index fund -> $2.26M (2008-2017)
assert abs(bet_funds_avg_final - 0.363) < 0.0005              # five funds-of-funds averaged +36.3% in total
assert BET["payout"] > 2.2 * M                                 # Girls Inc. got "over $2.2 million"
assert 0.143 < decade_brk < 0.144 and 0.148 < decade_sp < 0.149   # 2016-2025: 14.3% vs 14.8% a year (index won)
assert decade_mult_sp > decade_mult_brk                        # [REU26] "outperformed ... over the last decade"
assert first30_brk > 0.27 and first30_sp < 0.10                # first 30 table years ~28% vs ~10%
assert 0.110 < last30_brk < 0.111 and 0.103 < last30_sp < 0.104   # last 30 (1996-2025): 11.1% vs 10.4%
assert years_beat == 40                                        # beat the index in 40 of 61 years
assert worst[0] == (-48.7, 1974) and worst[1] == (-31.8, 2008)
assert TABLE[2025][0] < TABLE[2025][1]                         # 2025: 10.9% vs 17.9% - the index won
assert 352 * B < CASH_SEP2026["net_reported"] < 353 * B        # "about $352 billion in cash and T-bills" (30 Sep 2026)
assert 377 * B < cash_gross < 378 * B                          # gross balance-sheet total; do NOT mix with $352.3B
assert 0.28 < cash_share_of_mcap < 0.29                        # cash ~ 29% of the market value: don't say "a third"
assert 26 * B < TAX_2024 < 27 * B and TAX_1965 == 0            # "$0 in 1965 ... $26.8 billion in 2024"
assert round(FLOAT_SEP2026 / B, 1) == 178.5
assert AGE_AT_DEATH == 2026 - BORN                             # born 30 Aug 1930, died 1 Dec 2026
assert 157 * B < holdings_value < 158 * B                      # his remaining shares ~ $157B at the 18 Dec close (info)
assert 8.0e7 < a_share_inr < 8.1e7                             # one A share ~ ₹8.03 crore (₹93.01/$, 24 Dec 2026)
assert 32.7e12 < cash_inr < 32.8e12                            # cash ~ ₹32.8 lakh crore (same rate)

# ================================================================ title idea (FILM_BRIEF: <= 60 chars, search phrase first)
TITLE_IDEA = "Warren Buffett's 'Dumbest' Stock Is Now Worth $1.2 Trillion"     # his word ([CNBC10]); value [CNBC26]
TITLE_ALTERNATES = ["How Warren Buffett Turned a Dying Mill Into $1.2 Trillion",
                    "How Warren Buffett Built Berkshire From a Dying Textile Mill",
                    "Warren Buffett's Berkshire: A Dying Mill to $1.2 Trillion"]
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)     # FILM_BRIEF <= 60 (brief: < 70)
assert mcap_latest >= 1.2 * T_ and mcap_dec1 >= 1.2 * T_                 # "$1.2 trillion" holds at both dated closes

LATEST = dict(letter="2025 letter (Greg Abel, signed 28 Feb 2026; table 1965-2025)",
              quarter="Q3 2026 (10-Q and release, 7 Nov 2026; data at 30 Sep 2026)",
              thirteen_f="13F for 30 Sep 2026 (filed 16 Nov 2026)",
              price=f"Class A close {LATEST_CLOSE_DATE}: ${PRICE[LATEST_CLOSE_DATE][0]:,.2f}")

TIME_SENSITIVE = {
    "share price / market value": "Latest two-source close is 18 Dec 2026 ($863,236.63, ~$1.22T). Re-check on the voice "
                                  "day and say 'about $1.2 trillion' with the date on screen.",
    "Q4 2026 / 2026 letter": "Berkshire's 2026 annual report and letter come out in late Feb 2027, after the airing: the "
                             "film's record ends with 2025 (19.7% vs 10.5%). Do not extrapolate 2026.",
    "cash": "$352.3B is at 30 Sep 2026 (Q3 10-Q). Q4 figures arrive in Feb 2027.",
    "rupee": "₹93.01 per $ (PTI close, 24 Dec 2026). Use ₹ only for the one-share price, with rate and date.",
    "estate": "After his death (1 Dec 2026) his shares pass under his estate plan to four family foundations; no "
              "official figure for the estate has been published that we found. Say nothing about amounts.",
    "2027 meeting": "Berkshire said it will honor him at the next annual meeting (date not confirmed in our sources).",
}

LEFT_OUT = """
- Cause of death, last days, health: not disclosed by Berkshire; nothing is said about them.
- Net worth at death: CNBC "about $160 billion", CBS/Bloomberg "$158 billion", Forbes $154B (1 Nov 2026, Short 082).
  Outlets differ and the figure is not the story: left out, except the Short 082 callback ($250M at 52, 1982).
- "Rule No. 1: never lose money": no primary text found; only CNBC (2017) quoting HBO's documentary, where he credits
  Ben Graham. If used, say "he said in a 2017 documentary"; better, quote the 2023 letter's "Never risk permanent loss
  of capital" (READ).
- The NYT op-ed (Oct 2008) could not be opened (nytimes.com blocks automated reading): its fear/greed sentence is
  SECOND. Use the 1986 letter's wording (READ) on screen. The op-ed's facts used are only "Buy American. I Am." and
  that his personal account held only US government bonds before (also in Berkshire's own tribute, READ).
- "$200 billion mistake": his own 2010 estimate on CNBC (Berkshire "would be worth twice as much"; it was worth about
  $205.6B then, SECOND). It is a what-if, not an accounting loss: say "he later called it a $200 billion blunder".
  Separately, in 2014 he called buying NICO for Berkshire instead of his partnership "a colossal mistake" that
  diverted "$100 billion or so" from his partners: a different mistake; do not merge the two figures.
- Buffett Partnership returns 1957-1969, Munger's partnership, Blue Chip Stamps and Wesco details: true but a second
  story; only "See's was bought through Blue Chip Stamps, later merged into Berkshire" is kept.
- See's earnings after 2014: no later cumulative figure in the letters 2015-2025; only "$1.9 billion pre-tax by 2014,
  on $40 million of added investment" is used (with its year).
- Apple sale proceeds: Berkshire reports total equity sales ($143.4B in 2024) but not Apple's share of them, so no
  "Apple sale made $X" figure. Share counts (13F) and year-end values are used instead. Apple's price per share is not
  needed and not sourced. Alphabet (new top-five holding by Sep 2026) is left out: not part of this story.
- Kraft Heinz write-downs, Precision Castparts, Pilot, Occidental, Japan trading houses, the Todd Combs/Ted Weschler
  roles, OxyChem and Taylor Morrison deals: real but off the spine. One line at most for "Berkshire kept buying
  businesses under Abel" (OxyChem, Jan 2026; Taylor Morrison, Jul 2026).
- The 1965 market value: about 1.02M shares x about $18.50 = roughly $19M mixes an April share count with a
  September price: not shown. Use net worth $22M (end of fiscal 1964) vs equity $761.4B (Sep 2026) instead.
- Book value per share now: Berkshire stopped publishing it in the table; not used.
- The yearly table's S&P figures are pre-tax and Berkshire's after-tax (Berkshire's own note in earlier letters); the
  film shows the table as Berkshire publishes it, with the source.
- The 2026 share-price gain (+14.4% to 18 Dec) is partial-year: never put it in the 1965-2025 table.
- Politics: Buffett's views on taxes, candidates and policy; Salomon (1991) beyond Berkshire's own quote: left out.
- The Gates Foundation pledge history (2006 onward) and the 2024-2025 changes to it: not needed; only the 99% pledge
  and "more than $60 billion donated" (CNBC) are kept.
- Class A "never split": widely known but no Berkshire sentence was opened saying it. Safe wording: "the same Class A
  share" (Berkshire added a separate Class B share in 1996).
- Hagiography: lines such as "greatest investor of all time" are Greg Abel's opinion; quote them only as his words or
  not at all.
"""

STORY = """
Six chapters + hook, ~1,300-1,600 words, facts only from this file. Tense: past for Buffett (he died 1 Dec 2026).

HOOK (<= 45 s). Frame 0: "12.5¢" huge, beside "$1.2 TRILLION". Spring 1964: Berkshire Hathaway's boss offered Buffett
$11.375 a share, an eighth of a point less than the $11.50 they had agreed [BRK-2014]. Annoyed, he did not sell - he
bought control of the company. He later called it "the dumbest stock I ever bought" and a $200 billion blunder [CNBC10]. That
company that grew out of that dying mill is worth about $1.2 trillion (Dec 2026) [CNBC26/247W]. Promise: how a textile mill became one of the
world's most valuable companies, the engine inside it, and what an ordinary investor can actually copy (and can't).
One factual line: Buffett died on 1 December 2026, at 96 [BRK-PR-1201-26]. Open loop A: "So how does the dumbest
stock he ever bought end up paying the biggest tax bill in American history?" (pays off in ch. 5).

1. THE CIGAR BUTT (1962-1965). The industry was dying and the board knew it: 1954 minutes [BRK-2014]. 14 plants,
   10,000 workers in 1955; seven years of losses; nine plants shut. Dec 1962: shares at $7.50 vs $10.25 of working
   capital - the "cigar butt" with one free puff. May 1964: the 12.5-cent quarrel, "a monumentally stupid decision".
   By April 1965 he owned 38.6%; control in May 1965, aged 34; over a quarter of his partnership's money in a
   terrible business: "the dog who caught the car". Open loop: "He had caught the car. Now he had to drive it."

2. THE ANCHOR (1965-1985). Two good years, then 18 years of struggle; Waumbec (1975) a second mill, "a disaster";
   the textile operation closed in 1985 [BRK-2014]. His verdicts: 2024 letter "a mistake - my mistake" that plagued
   Berkshire for two decades; 2010 CNBC "This is $200 billion." Net worth had fallen from $55M (1955) to $22M (1964).
   Turn: "But in 1967, he put something inside the mill that changed everything."

3. THE ENGINE: FLOAT. 1967: National Indemnity for $8.6M, a deal done in 15 minutes on a homemade contract.
   Float in plain words (his and Abel's): customers pay premiums now, claims come later; meanwhile Berkshire invests
   money "that does not belong to us". The float ladder (true scale on a log axis, or as a pull-back): $19M (1967),
   $237M (1980), $27.9B (2000), $176B (2025) - over 9,000x. And "so far ... cost us less than nothing" [BRK-2021].
   GEICO: in 1951 Buffett put about 65% of his net worth into it; Berkshire 33% by 1980 for $45.7M; the other half for
   $2.3B; wholly owned 2 Jan 1996. India beat: Ajit Jain, born and raised in India, walked in in 1986 with no insurance
   experience and built the reinsurance arm - Buffett: "you could swap me for him ... Make the trade!" [BRK-2016].
   Open loop: "Billions of other people's money, for free. So what did he buy with it?"

4. FOUR BUYS. See's (1972): $25M (he had refused $30M) -> $1.9B pre-tax by 2014 on $40M added: 76x the price,
   "Envision rabbits breeding." Coca-Cola, callback only: $1.3B (1988-1994) -> $816M of dividends in 2025 alone, 63%
   of the cost every year (Short 150). BNSF (2009-10): $44B incl. $10B debt, "an all-in wager on the economic future
   of the United States"; $4.4B dividend to Berkshire in 2025. Apple (2016-18): ~$36B for over a billion shares ->
   $174.3B at end-2023; then about two-thirds of the shares sold between late 2023 and Sep 2024 (13F) - patience is not the same as never selling.
   Re-hook: "Put it all together, and you get the most famous scoreboard in investing."

5. THE SCOREBOARD, AND THE MILL'S REVENGE. Berkshire's own table: 19.7% a year vs 10.5% for the S&P 500 with
   dividends, 1965-2025; $1,000 -> about $61M vs about $462K (132x). Losing years too: -48.7% (1974), -31.8% (2008).
   $1 trillion close on 28 Aug 2024 (first US company outside tech). Payoff of loop A: in 1965 the mill paid no income
   tax; in 2024 Berkshire paid $26.8B, more than the US government had ever received from any company, ~5% of all US
   corporate tax; a $1M cheque every 20
   minutes for all of 2024 would still fall short [BRK-2024]. One dividend in 60 years: 10 cents, 1967. Handover:
   May 2025 announcement; Abel CEO 1 Jan 2026; $352B in cash and T-bills (30 Sep 2026); Chairman Emeritus Sep 2026;
   died 1 Dec 2026. "More than 99%" of his wealth pledged to philanthropy (Giving Pledge, 2010); over $60B given.
   Callback (one line): most of his own wealth came late - $250M at 52 (Short 082).

6. WHAT YOU CAN COPY - AND WHAT YOU CAN'T. Pays off the hook's promise. His advice to ordinary investors was not
   "buy Berkshire": his will tells the trustee for his wife "90% in a very low-cost S&P 500 index fund", 10% in short-
   term government bonds [BRK-2013]. The $1M bet: index +125.8% vs funds-of-funds averaging +36.3% (2008-2017);
   "Performance comes, performance goes. Fees never falter." Copyable habits: low cost; patience ("ten years ... ten
   minutes"); circle of competence; fearful when others are greedy (1986). Can't copy: free float, $44B deals, a 1960s
   starting point; his edge shrank with size - 28%/yr in the first 30 table years, 11.1% vs 10.4% in the last 30, and
   the index won over 2016-2025 (14.8% vs 14.3%) and in 2025 [REU26]; "our size takes its toll". On-screen: past
   results do not predict future returns; for education only; no security is recommended. End on the compounding
   picture and his last Thanksgiving line: kindness "compounds, and at a better rate than anything Charlie and I ever
   bought" [BRK-PR-1116-26].
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# ======================================================================== THE FILM BLOCK (stage 1, 28 Dec 2026)
# Every on-screen and spoken figure, computed from the MODEL BLOCK and asserted. Later stages add blocks BELOW this one.
# (Oswald, the `cond` font, has ¢ ₹ ≈ − – · ×; it has NO arrow glyph: write "TO" or draw items.Arrow.)

# ---------------------------------------------------------------- 1. formatters
def usd(v, d=0):
    """$1,234 / $1,234.56"""
    return f"${v:,.{d}f}"


def usd_b(v, d=1):
    """$26.8 BILLION (v in dollars)"""
    return f"${v / B:,.{d}f} BILLION"


def usd_m(v, d=0):
    return f"${v / M:,.{d}f} MILLION"


def pct(v, d=1):
    """19.7% (v a fraction)"""
    return f"{v * 100:.{d}f}%"


# ---------------------------------------------------------------- 2. dated source labels (short, for the screen)
SRC_2014 = "BERKSHIRE HATHAWAY 2014 LETTER · 27 FEB 2015"
SRC_2024 = "BERKSHIRE HATHAWAY 2024 LETTER · 22 FEB 2025"
SRC_2025 = "BERKSHIRE HATHAWAY 2025 LETTER (GREG ABEL) · 28 FEB 2026"
SRC_2021 = "BERKSHIRE HATHAWAY 2021 LETTER · 26 FEB 2022"
SRC_2017 = "BERKSHIRE HATHAWAY 2017 LETTER · 24 FEB 2018"
SRC_2013 = "BERKSHIRE HATHAWAY 2013 LETTER · 28 FEB 2014"
SRC_1996 = "BERKSHIRE HATHAWAY 1996 LETTER · 28 FEB 1997"
SRC_1986 = "BERKSHIRE HATHAWAY 1986 LETTER · 27 FEB 1987"
SRC_CNBC10 = "CNBC, SQUAWK BOX · 18 OCT 2010"
SRC_CNBC26 = "CNBC · 1 DEC 2026"
SRC_PR1201 = "BERKSHIRE HATHAWAY RELEASE · 1 DEC 2026"
SRC_Q326 = "BERKSHIRE HATHAWAY Q3 2026 10-Q · 7 NOV 2026"
SRC_CLOSE = "CLASS A CLOSE, 18 DEC 2026 · 24/7 WALL ST AND STOCKANALYSIS.COM"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
COMPUTED_TABLE = "COMPUTED FROM BERKSHIRE'S TABLE"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH BERKSHIRE HATHAWAY"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED
PAST_RESULTS = "PAST RESULTS DO NOT PREDICT FUTURE RETURNS · NOT A RECOMMENDATION TO BUY ANY SHARE"

# ---------------------------------------------------------------- 3. the unit: ONE BOBBIN (a wooden bobbin wound with cobalt thread)
# Say the unit on every position that counts with bobbins; bobbins compared side by side share one pitch (one scale).
UNIT_SHARE_DOLLAR = "ONE BOBBIN = $1 A SHARE"          # 1E: price vs working capital vs book value (Dec 1962)
UNIT_PCT = "ONE BOBBIN = 1% OF THE SHARES"              # 1F: the stake in April 1965
UNIT_BILLION = "ONE BOBBIN = $1 BILLION"                # chapters II-VI: float, deals, tax, cash (planned)
UNIT_PLANT = "ONE MILL = ONE PLANT"                     # 1D: the 14 plants of 1955, 9 closed
BOB_1962 = (FIRST_BUY_PRICE, WORKING_CAPITAL_PS_1962, BOOK_PS_1962)    # 7.5, 10.25, 20.2 bobbins
assert BOB_1962 == (7.50, 10.25, 20.20)

# ---------------------------------------------------------------- 4. chapter 1 (lines 1-20): every on-screen string
# 1A the hook (frame 0): the gap, and what the company became
GAP = eighth                                            # $0.125 a share
GAP_S = "12.5¢"
assert abs(GAP * 100 - 12.5) < 1e-9
AGREED_S, OFFERED_S = usd(HANDSHAKE_PRICE, 2), usd(TENDER_PRICE, 3)     # "$11.50", "$11.375"
assert (AGREED_S, OFFERED_S) == ("$11.50", "$11.375")
FRACTIONS_S = ("11 1/2", "11 3/8")                      # the same prices in the eighths of the day (the voice says them)
assert abs(11.5 - HANDSHAKE_PRICE) < 1e-9 and abs(11 + 3 / 8 - TENDER_PRICE) < 1e-9
TENDER_S = f"BERKSHIRE'S TENDER LETTER · {TENDER_LETTER_DATE.upper()}"   # "6 MAY 1964"
TENDER_WORDS = "for $11.375 per share"                  # the letter's own words ([BRK-2014] quotes them)
BPL_S = f"HIS PARTNERSHIP (BPL) HELD ABOUT {BPL_STAKE_1964:.0%}"          # "ABOUT 7%"
MCAP = mcap_latest                                       # 1,418,900 x $863,236.63
MCAP_S = "$1.2 TRILLION"
assert 1.2 * T_ <= MCAP < 1.25 * T_ and round(MCAP / T_, 1) == 1.2      # "about $1.2 trillion"
MCAP_NOTE = "MARKET VALUE · AS OF 18 DEC 2026"
MCAP_CALC = (f"{A_EQUIV_SEP2026:,} CLASS A EQUIVALENTS (30 SEP 2026) × {usd(PRICE[LATEST_CLOSE_DATE][0], 2)}"
             f" = ${MCAP / T_:.2f} TRILLION · COMPUTED")
assert MCAP_CALC.endswith("= $1.22 TRILLION · COMPUTED")
MCAP_CNBC = "CNBC: $1.2 TRILLION AT THE 1 DEC 2026 CLOSE"
CONTROL_S = "MAY 1965 · CONTROL"
NAME_S = "BERKSHIRE HATHAWAY"
DUMBEST_SRC = SRC_CNBC10                                 # line 5: his words are spoken; the screen shows only the source
# 1C the promise and the open loop (the tax)
TAX_LOOP_S = ("INCOME TAX", "1965: $0", "2024: $ ? BILLION", "CHAPTER V")
assert TAX_1965 == 0
# 1D the dying industry (1954-1962)
MINUTES_DATE_S = "BOARD MINUTES · 29 JUL 1954"
MINUTES_WORDS = "The textile industry in New England started going out of business forty years ago."   # [BRK-2014]
PLANTS_1955, WORKERS_1955 = MERGER_1955["plants"], MERGER_1955["employees"]
PLANTS_LEFT = PLANTS_1955 - PLANTS_CLOSED_BY_1962
assert (PLANTS_1955, PLANTS_CLOSED_BY_1962, PLANTS_LEFT) == (14, 9, 5)
WORKERS_S = f"{WORKERS_1955:,} WORKERS"                  # "10,000 WORKERS"
MERGER_S = "1955 · THE MERGER"
SHRINK_S = f"−{NET_WORTH_SHRINK:.0%}"                     # "−37%": "more than a third"
assert 1 / 3 < NET_WORTH_SHRINK < 0.5
LOSS_YEARS_S = f"{LOSS_YEARS_AFTER_MERGER} YEARS OF LOSSES"
# 1E December 1962: the cigar butt
PRICE_1962_S, WC_1962_S, BOOK_1962_S = usd(FIRST_BUY_PRICE, 2), usd(WORKING_CAPITAL_PS_1962, 2), usd(BOOK_PS_1962, 2)
assert (PRICE_1962_S, WC_1962_S, BOOK_1962_S) == ("$7.50", "$10.25", "$20.20")
assert FIRST_BUY_PRICE < WORKING_CAPITAL_PS_1962 < BOOK_PS_1962     # "less than the working capital behind each one"
CIGAR_WORDS = Q_CIGAR
STUPID_WORDS = Q_STUPID
# 1F control (April-May 1965)
STAKE = stake_apr1965                                     # 392,633 / 1,017,547
STAKE_S = pct(STAKE)                                      # "38.6%"
assert STAKE_S == "38.6%" and round(STAKE * 100) == 39 and STAKE < 0.39     # "nearly 39%"
STAKE_SHARES_S = f"{BPL_SHARES_APR1965:,} OF {SHARES_APR1965:,} SHARES · APRIL 1965"
AGE_S = f"AGED {AGE_AT_CONTROL}"
assert AGE_AT_CONTROL == 34
QUARTER_S = "MORE THAN 25% OF HIS PARTNERSHIP'S MONEY"    # "more than a quarter"
assert BPL_CAPITAL_IN_BRK == 0.25
DOG_WORDS = Q_DOG

# ---------------------------------------------------------------- 5. the voice's figures, chapters 2-6 (asserted now)
# II the engine
MISTAKE_2010_S = "$200 BILLION"
assert MISTAKE_2010 == 200 * B
NICO_S = usd_m(NICO_PRICE, 1)                             # "$8.6 MILLION"
assert NICO_S == "$8.6 MILLION" and NICO_YEAR == 1967 and NICO_DEAL_MINUTES == 15
FLOAT_1967_S, FLOAT_1970_S = usd_m(FLOAT[1967]), usd_m(FLOAT[1970])   # "$19 MILLION", "$39 MILLION"
assert 1.9 < FLOAT[1970] / FLOAT[1967] < 2.2              # "it had doubled"
# III the first buys
SEES_PRICE_S, SEES_EARNED_S, SEES_ADDED_S = usd_m(SEES["price"]), usd_b(SEES["cum_pretax_2014"]), usd_m(SEES["added_2014"])
assert (SEES_PRICE_S, SEES_EARNED_S, SEES_ADDED_S) == ("$25 MILLION", "$1.9 BILLION", "$40 MILLION")
assert 40 <= 2014 - SEES["year"] < 45                     # "over the next four decades" (1972-2014)
SEES_MULT_S = f"{round(sees_mult)}×"                      # "76×"
assert SEES_MULT_S == "76×"
assert GEICO_1951["share_of_net_worth"] > 0.5            # "most of his own net worth" (more than 65%)
GEICO_1980_S = usd_m(GEICO_BRK_BY_1980, 1)                # "$45.7 MILLION" for 33.3%: "a third"
assert abs(GEICO_STAKE_1980 - 1 / 3) < 0.001
FLOAT_1980_S, FLOAT_1990_S = usd_m(FLOAT[1980]), usd_b(FLOAT[1990])   # "$237 MILLION", "$1.6 BILLION"
assert FLOAT_1990_S == "$1.6 BILLION" and FLOAT[1990] > 1.6 * B       # "passed $1.6 billion"
COKE_COST_S, COKE_DIV_S = usd_b(COKE["total_cost"]), usd_m(COKE["div_2025"])     # "$1.3 BILLION", "$816 MILLION"
COKE_PCT_S = f"{coke_div_on_cost:.0%}"                    # "63%": "about 63%"
assert COKE_PCT_S == "63%"
# IV the big buys
GEICO_HALF_S = usd_b(GEICO_HALF_PRICE)                    # "$2.3 BILLION"
FLOAT_2000_S = usd_b(FLOAT[2000])                         # "$27.9 BILLION"
assert FLOAT_2000_S == "$27.9 BILLION"
BET_PRIZE_S = usd(BET["prize"])                           # "$1,000,000"
assert 0.30 < -TABLE[2008][0] / 100 < 1 / 3              # 2008: −31.8%, "nearly a third"
assert TABLE[2008][1] == -37.0                           # line 51: "as the S&P 500 fell 37%" (with dividends)
BNSF_S = usd_b(BNSF["deal_value"], 0)                     # "$44 BILLION" (incl. $10B debt)
assert BNSF_S == "$44 BILLION"
assert 4.0 <= BNSF["div_avg5"] / B and BNSF["div_2025"] / B < 4.5    # "about $4 billion a year" (2025: $4.4B; 5-yr avg $4.1B)
APPLE_COST_S = usd_b(APPLE["ye2018"][1], 0)               # "$36 BILLION" (cost at end-2018)
assert APPLE_COST_S == "$36 BILLION" and APPLE_13F["2018-06-30"] > 1 * B
FLOAT_2018_S = usd_b(FLOAT[2018], 0)                      # "$123 BILLION"
# V the scoreboard
APPLE_2023_S = usd_b(APPLE["value_ye2023"], 0)            # "$174 BILLION": "almost five times their cost"
assert APPLE_2023_S == "$174 BILLION" and 4.5 < apple_peak_mult < 5
assert abs(apple_sold_2324 - 2 / 3) < 0.01               # "about two-thirds" (67.2%), Sep 2023 -> Sep 2024
TAX_2024_S = usd_b(TAX_2024)                              # "$26.8 BILLION"
CHECKS_2024 = round(checks_2024 / CHECK)                  # 26,352 checks of $1M
assert CHECKS_2024 == 26_352 and checks_2024 < TAX_2024
CAGR_S = (pct(CAGR_BRK), pct(CAGR_SP))                    # ("19.7%", "10.5%")
assert CAGR_S == ("19.7%", "10.5%")
OVERALL_S = (f"{OVERALL_BRK_PCT:,}%", f"{OVERALL_SP_PCT:,}%")      # ("6,099,294%", "46,061%")
THOUSAND_S = (usd(round(thousand_brk, -6)), usd(round(thousand_sp, -3)))   # ("$61,000,000", "$462,000")
assert THOUSAND_S == ("$61,000,000", "$462,000")
assert years_beat == 40 and len(TABLE) == 61 and worst[0] == (-48.7, 1974)   # "forty of sixty-one", "almost half"
PRICE_NOW = PRICE[LATEST_CLOSE_DATE][0]
PRICE_NOW_S = usd(PRICE_NOW, 2)                           # "$863,236.63"
assert PRICE_NOW > 860_000 and PRICE["24 Dec 2026"][0] > 860_000     # "now trades above $860,000"
PRICE_MULT_S = f"{price_mult_1962:,.0f}×"                 # "115,098×" ($7.50 -> 18 Dec 2026 close)
assert 115_000 < price_mult_1962 < 115_200
DIED_S = f"{DIED.upper()} · AGED {AGE_AT_DEATH}"          # "1 DEC 2026 · AGED 96"
assert DIED_S == "1 DEC 2026 · AGED 96"
# VI what you can copy
assert round(first30_brk * 100) == 28 and round(last30_brk * 100) == 11      # "about 28%", "about 11%"
assert round(first30_sp * 100) == 10 and round(last30_sp * 100) == 10        # "about 10% in both"
DECADE_S = (pct(decade_brk), pct(decade_sp))              # ("14.3%", "14.8%")
assert DECADE_S == ("14.3%", "14.8%")
BET_S = (pct(BET["sp_final"]), pct(bet_funds_avg_final))  # ("125.8%", "36.3%")
assert BET_S == ("125.8%", "36.3%")
GIRLS_S = usd(BET["payout"])                              # "$2,222,279": "more than $2.2 million"
assert BET["payout"] > 2.2 * M
INDEX_WORDS = QUOTES["index_2013"][0]                     # the will's instruction, WITHOUT the fund brand
assert "Vanguard" not in INDEX_WORDS

# ---------------------------------------------------------------- 6. the signs: CHAPTERS (J: numeral, title, sub) and PAYOFF (U)
CHAPTERS = {1: ("I", "THE CIGAR BUTT", "1954-1965 · A DYING MILL"),
            2: ("II", "THE ENGINE", "1965-1970 · INSURANCE AND FLOAT"),
            3: ("III", "THE FIRST BUYS", "1972-1990 · SEE'S, GEICO, COCA-COLA"),
            4: ("IV", "GOING BIG", "1995-2018 · GEICO, BNSF, APPLE"),
            5: ("V", "THE SCOREBOARD", "2023-2026 · THE RECORD, THE TAX, THE HANDOVER"),
            6: ("VI", "WHAT TO COPY", "THE INDEX FUND AND THE BET")}
# PAYOFF[ch] = (kicker, line, accent line): painted on chapter ch's U sign as the chapter ends. A later stage may refine
# its own chapters' payoffs by re-assigning PAYOFF[ch] in ITS OWN block at the end of this file (scene.py reads PAYOFF).
PAYOFF = {1: ("I · THE CIGAR BUTT", "MAY 1965: CONTROL OF A DYING MILL, AGED 34", "MORE THAN 25% OF HIS PARTNERSHIP'S MONEY IN IT"),
          2: ("II · THE ENGINE", "1967: AN INSURER FOR $8.6 MILLION", "FLOAT: $19 MILLION IN 1967, $39 MILLION BY 1970"),
          3: ("III · THE FIRST BUYS", "SEE'S: $25 MILLION IN 1972, $1.9 BILLION PRE-TAX BY 2014", "FLOAT: $1.6 BILLION BY 1990"),
          4: ("IV · GOING BIG", "BNSF: ABOUT $44 BILLION, DEBT INCLUDED", "FLOAT: $123 BILLION BY 2018"),
          5: ("V · THE SCOREBOARD", "19.7% A YEAR VS 10.5% · 1965-2025", "BERKSHIRE'S OWN TABLE"),
          6: ("VI · WHAT TO COPY", "LOW COSTS · PATIENCE · WHAT YOU UNDERSTAND", "PAST RESULTS DO NOT PREDICT FUTURE RETURNS")}
assert all(len(p) == 3 for p in PAYOFF.values()) and set(PAYOFF) == set(CHAPTERS) == set(range(1, 7))
LEGEND = "THE MILL AT FIRST LIGHT · AN IMAGINARY NEW ENGLAND TEXTILE MILL, DRAWN FOR THIS FILM · " + DISCLAIMER


# ======================================================================== STAGE 2 BLOCK (chapters II-III + line 73, 28 Dec 2026)
# Added by stage 2 below stage 1's FILM BLOCK (the MODEL BLOCK and stage 1's asserts are untouched). Every figure is
# computed from the blocks above or read from the research docstring (asserted against __doc__ where it is only there).
_DOC = __doc__ or ""

# ---------------------------------------------------------------- line 73 (re-worded and re-voiced by stage 2)
# Line 73 now says "now trades for more than $800,000 a share" (was "above $860,000": the 18 Dec close was only 0.4%
# above that, and a dip before the 15 Jan 2027 airing would have made it false; a YouTube video cannot be edited).
# On screen (stage 3, 5F) keep the DATED close: PRICE_NOW_S ($863,236.63) with "AS OF 18 DEC 2026" / SRC_CLOSE.
PRICE_FLOOR = 800_000
PRICE_FLOOR_S = f"MORE THAN {usd(PRICE_FLOOR)}"                # "MORE THAN $800,000"
assert PRICE_FLOOR_S == "MORE THAN $800,000"
assert PRICE_NOW > PRICE_FLOOR and PRICE["1 Dec 2026"][0] > PRICE_FLOOR and PRICE["24 Dec 2026"][0] > PRICE_FLOOR
assert PRICE_NOW / PRICE_FLOOR - 1 > 0.07                      # the 18 Dec close is 7.9% above the spoken floor

# ---------------------------------------------------------------- II THE ENGINE (lines 21-33)
# 2A the textile years: "During the 18 years following 1966, we struggled unremittingly with the textile business"
STRUGGLE_S = f"{STRUGGLE_YEARS} YEARS"                         # "18 YEARS"
STRUGGLE_AFTER = 1966
assert STRUGGLE_S == "18 YEARS" and "During the 18" in _DOC and "years following 1966" in _DOC
STRUGGLE_ENDS = (STRUGGLE_AFTER + 1, STRUGGLE_AFTER + STRUGGLE_YEARS)   # the tally runs 1967 ... 1984
assert STRUGGLE_ENDS == (1967, 1984) and STRUGGLE_ENDS[1] == TEXTILE_CLOSED - 1    # closed in 1985
UNIT_YEAR = "ONE STROKE = ONE YEAR"                            # the tally (a picture of the count)
SHUT_1962_S = f"1955-1962: {PLANTS_CLOSED_BY_1962} OF {PLANTS_1955} SHUT"     # 1D's icons, recalled
# 2B his verdicts: the 2024 letter (Q_MISTAKE_2024) and the 2010 what-if (CNBC)
WHATIF_S = "HIS 2010 WHAT-IF"
WHATIF_NOTE = "NOT AN ACCOUNTING LOSS"
WHATIF_MULT = 2                                                # "Berkshire would be worth twice as much as it is now."
assert "worth\n          twice as much" in _DOC or "twice as much" in _DOC
WHATIF_X2_S = f"×{WHATIF_MULT} · HIS WHAT-IF"
WHATIF_GAP_S = "THE " + MISTAKE_2010_S                         # the dashed half of the what-if bar: "THE $200 BILLION"
# 2C National Indemnity, 1967
NICO_ALSO_S = "WITH NATIONAL FIRE & MARINE"                    # [BRK-2014] [BRK-2021] (the research: NICO + NF&M)
assert "National Fire & Marine" in open(__file__).read()
NICO_MIN_S = f"{NICO_DEAL_MINUTES} MINUTES"                    # "15 MINUTES"
CONTRACT_PAGES = 1.5                                           # a "1 1/2-page" homemade contract
CONTRACT_S = "1½ PAGES"
assert "1 1/2-page" in _DOC and abs(CONTRACT_PAGES - 1.5) < 1e-9
NO_LAWYER_S = "NO LAWYERS"                                     # "Neither side used a lawyer"
assert "Neither side used a lawyer" in _DOC
# 2D float (an ILLUSTRATION of premiums in now, claims paid later, the money held in between)
ILLUSTRATION = "ILLUSTRATION"
assert "money-up-front, loss-payments-later" in _DOC
# 2E the float in bobbins: ONE BOBBIN = $1 BILLION (UNIT_BILLION)
FLOAT_BOB = {y: FLOAT[y] / B for y in (1967, 1970, 1980, 1990)}   # 0.019, 0.039, 0.237, 1.632 bobbins
assert [round(FLOAT_BOB[y], 3) for y in (1967, 1970, 1980, 1990)] == [0.019, 0.039, 0.237, 1.632]
FLOAT_BOB_S = {y: f"= {FLOAT_BOB[y]:.3f} OF A BOBBIN" for y in (1967, 1970, 1980)}   # "= 0.019 OF A BOBBIN" ...
DOUBLED_S = f"×{FLOAT[1970] / FLOAT[1967]:.2f} · COMPUTED"     # "×2.05 · COMPUTED" ("it had doubled")
assert DOUBLED_S == "×2.05 · COMPUTED"
SRC_FLOAT_6770 = "1967: 2021 LETTER · 1970: 2014 LETTER"

# ---------------------------------------------------------------- III THE FIRST BUYS (lines 34-45)
# 3A/3B See's Candies (bought by Blue Chip Stamps, later merged into Berkshire), one scale: ONE BOBBIN = $25 MILLION
SEES_NAME = "SEE'S CANDIES"
SEES_WITH_S = "WITH CHARLIE MUNGER"
SEES_VIA_S = ("BOUGHT THROUGH BLUE CHIP STAMPS,", "LATER MERGED INTO BERKSHIRE")
SEES_ASK_S = "THE SELLERS ASKED " + usd_m(SEES["asking"])       # "THE SELLERS ASKED $30 MILLION"
UNIT_SEES = "ONE BOBBIN = " + usd_m(SEES["price"])             # "ONE BOBBIN = $25 MILLION" (= the price)
SEES_BOB_EARNED = SEES["cum_pretax_2014"] / SEES["price"]      # 76 bobbins
SEES_BOB_ADDED = SEES["added_2014"] / SEES["price"]            # 1.6 bobbins
assert round(SEES_BOB_EARNED, 9) == 76 and abs(SEES_BOB_ADDED - 1.6) < 1e-9
SEES_BOB_S = (f"{SEES_BOB_EARNED:.0f} BOBBINS", f"{SEES_BOB_ADDED:.1f} BOBBINS")   # ("76 BOBBINS", "1.6 BOBBINS")
SEES_YEARS_S = f"{SEES['year']}-2014"                          # "1972-2014"
RABBITS_WORDS = QUOTES["sees_rabbits"][0]                      # "(Envision rabbits breeding.)"
# 3C GEICO: 1951 (his own money; screen only), 1976 Berkshire buys in, 1980 a third for $45.7M
GEICO_NAME = "GEICO"
GEICO_1951_S = (f"{GEICO_1951['shares']} SHARES FOR {usd(GEICO_1951['cost'])}",
                f"MORE THAN {GEICO_1951['share_of_net_worth']:.0%} OF HIS NET WORTH")   # [BRK-1995]
assert GEICO_1951_S == ("350 SHARES FOR $10,282", "MORE THAN 65% OF HIS NET WORTH") and "350 shares for $10,282" in _DOC
GEICO_BUY_YEAR = 1976                                          # [BRK-1995] "a large interest" in the second half of 1976
assert "second half of 1976" in _DOC
GEICO_1976_S = ("BERKSHIRE", "BUYS IN")
GEICO_1980_PCT_S = pct(GEICO_STAKE_1980)                       # "33.3%"
assert GEICO_1980_PCT_S == "33.3%" and GEICO_1980_S == "$45.7 MILLION"
# 3D float 1980 on the $1 billion bobbin; 1985 the textile operation closed
TEXTILE_S = (f"{TEXTILE_CLOSED} · TEXTILES", "CLOSED")         # "1985 · TEXTILES" / "CLOSED"
assert TEXTILE_CLOSED == 1985
# 3E Ajit Jain, 1986 ([BRK-2016]: joined "on a Saturday in 1986" without "a day's experience in the insurance
# business"; [BRK-PR-1110-25]: "born and raised in India")
AJIT_NAME = "AJIT JAIN"
AJIT_S = ("FROM INDIA", "NEW TO INSURANCE")
assert AJIT_JOINED == 1986 and "born and raised in" in _DOC and "a day's experience" in _DOC
SRC_AJIT = "BERKSHIRE HATHAWAY 2016 LETTER · RELEASE OF 10 NOV 2025"
SRC_2016 = "BERKSHIRE HATHAWAY 2016 LETTER · 25 FEB 2017"
# 3F Coca-Cola (callback only, plain type) and the float in 1990
COKE_NAME = "COCA-COLA"
COKE_YEARS_S = "1988-" + COKE["completed"][-4:]                # "1988-1994"
assert COKE_YEARS_S == "1988-1994"
COKE_DIV_FRAC = coke_div_on_cost                               # 0.628: the 2025 dividend over the cost
COKE_PCT_COST_S = COKE_PCT_S + " OF THE COST"                  # "63% OF THE COST"
COKE_DIV_2025_S = COKE_DIV_S + " · 2025"                       # "$816 MILLION · 2025"
SRC_COKE = "COST: 2022 LETTER · DIVIDEND: 2025 LETTER"
FLOAT_LADDER = [(y, FLOAT_BOB[y]) for y in (1967, 1970, 1980, 1990)]   # the float so far, one scale ($1B bobbins)
FLOAT_LADDER_S = {y: f"${FLOAT[y] / M:,.0f}M" for y in (1967, 1970, 1980)}   # "$19M", "$39M", "$237M"
assert FLOAT_LADDER_S == {1967: "$19M", 1970: "$39M", 1980: "$237M"}
PASSED_S = "PASSED " + FLOAT_1990_S
FLOAT_1990_EXACT_S = usd_m(FLOAT[1990])                       # "$1,632 MILLION" (the 2014 letter's table)
assert FLOAT_1990_EXACT_S == "$1,632 MILLION" and round(FLOAT[1990] / B, 1) == 1.6                            # "PASSED $1.6 BILLION"
assert FLOAT[1990] > 1.6 * B



# ======================================================================== STAGE 3 BLOCK (chapters IV-V, 28 Dec 2026)
# Added by stage 3 below the stage-2 block (the MODEL BLOCK and the stage 1-2 asserts are untouched). Every figure is
# computed from the blocks above or read from the research docstring (asserted against it, whitespace normalised).
_DOCN = " ".join(_DOC.split())
APPROX = "≈ "                                                   # Oswald has ≈

# ---------------------------------------------------------------- IV GOING BIG (lines 46-58)
# 4A GEICO's other half (1995) [BRK-1995] [BRK-1996]
GEICO_OWNED_S = ("ALREADY OWNED", "ABOUT HALF, VIA GEICO'S BUYBACKS")      # "~50% by 1995 through GEICO's buybacks"
assert 0.45 < GEICO_STAKE_1995 < 0.55 and "half of the company we didn't own" in _DOCN
GEICO_OTHER_S = ("THE OTHER HALF", "AGREED IN 1995")
assert GEICO_HALF_S == "$2.3 BILLION"
GEICO_WHOLLY_S = "WHOLLY OWNED · " + GEICO_WHOLLY_OWNED.upper()           # "WHOLLY OWNED · 2 JAN 1996"
assert GEICO_WHOLLY_S == "WHOLLY OWNED · 2 JAN 1996" and "wholly-owned subsidiary of Berkshire on January 2, 1996" in _DOCN
SRC_GEICO95 = "BERKSHIRE HATHAWAY 1995 AND 1996 LETTERS"
# 4B the float in 2000 on the $1 billion bobbin (UNIT_BILLION)
FLOAT_BOB_2000 = FLOAT[2000] / B                                          # 27.871 bobbins (27.9)
assert round(FLOAT_BOB_2000, 1) == 27.9 and FLOAT_2000_S == "$27.9 BILLION"
FLOAT_JUMP = FLOAT[2000] / FLOAT[1990]                                    # 1990 -> 2000: 17.1x
FLOAT_JUMP_S = f"×{FLOAT_JUMP:.0f} IN TEN YEARS · COMPUTED"               # "×17 IN TEN YEARS · COMPUTED"
assert 17.0 < FLOAT_JUMP < 17.2 and FLOAT_JUMP_S == "×17 IN TEN YEARS · COMPUTED"
FLOAT_BOB_2000_S = f"{FLOAT_BOB_2000:.1f} BOBBINS"                       # "27.9 BOBBINS"
FLOAT_1990_BOB_S = f"{FLOAT_BOB[1990]:.1f} BOBBINS"                       # "1.6 BOBBINS"
assert (FLOAT_BOB_2000_S, FLOAT_1990_BOB_S) == ("27.9 BOBBINS", "1.6 BOBBINS")
SRC_FLOAT_2000 = "BERKSHIRE HATHAWAY 2014 LETTER (FLOAT TABLE)"
# 4C THE BET (open loop B: chapter VI fills the racks) [BRK-2017]
BET_MADE_S = BET["made"].upper()                                          # "19 DEC 2007"
BET_YEARS_S = BET["years"]                                                # "2008-2017"
assert (BET_MADE_S, BET_YEARS_S, BET_PRIZE_S) == ("19 DEC 2007", "2008-2017", "$1,000,000")
PROTEGE_S = "PROTÉGÉ PARTNERS"                                            # the firm's name (the research writes Protege)
assert "Protege Partners picked five funds-of-funds (200+ hedge funds)" in _DOCN
BET_SIDES_S = (("INDEX FUND", "S&P 500 · ONE FUND"), ("5 FUNDS-OF-FUNDS", "200+ HEDGE FUNDS INSIDE"))
BET_PICKED_S = "PICKED BY " + PROTEGE_S
BET_CHARITY_S = "TO CHARITY"                                               # the prize went to the winning side's charity
BET_LOOP_S = "THE RESULT: CHAPTER VI"
# the racks' unit for chapter VI (stage 4 fills them): ONE BOBBIN = $100,000; $1M each way at the start
BET_UNIT = 100_000
UNIT_BET = "ONE BOBBIN = $100,000"
BET_RACK = (6, 4)                                                         # pegs per rack: 6 across x 4 rows = 24
BET_BOB = (bet_sp_end / BET_UNIT, bet_funds_end / BET_UNIT)               # 22.58 (index fund) vs 13.63 (funds' average)
assert 22.5 < BET_BOB[0] < 22.6 and 13.6 < BET_BOB[1] < 13.7 and BET_RACK[0] * BET_RACK[1] >= BET_BOB[0]
SRC_BET = "BERKSHIRE HATHAWAY 2017 LETTER · 24 FEB 2018"
# 4D 2008 (the table's row) [BRK-2025]
CRASH_SP_S, CRASH_BRK_S = f"−{-TABLE[2008][1]:.1f}%", f"−{-TABLE[2008][0]:.1f}%"   # "−37.0%", "−31.8%"
assert (CRASH_SP_S, CRASH_BRK_S) == ("−37.0%", "−31.8%")
CRASH_THIRD_S = "1/3"                                                     # the gauge's one-third tick ("nearly a third")
assert -TABLE[2008][0] < 100 / 3 < -TABLE[2008][1]
SRC_CRASH = "BERKSHIRE'S TABLE, 2025 LETTER · S&P 500 WITH DIVIDENDS"
PHOTO_NYSE_S = ("THE NYSE FLOOR · AN EARLIER ARCHIVE PHOTO, NOT 2008", "PHOTO: BERNARD GOTFRYD · LIBRARY OF CONGRESS · CC0")
# 4E BNSF [BRK-BNSF] [BRK-2025]
BNSF_NAME = "BNSF"
BNSF_DATE_S = BNSF["announced"].upper()                                   # "3 NOV 2009"
BNSF_REST_S = f"THE {BNSF['pct_bought'] * 100:.1f}% NOT YET OWNED · ${BNSF['per_share']} A SHARE"   # "THE 77.4% ... $100 A SHARE"
assert BNSF_REST_S == "THE 77.4% NOT YET OWNED · $100 A SHARE"
BNSF_DEAL_S = APPROX + BNSF_S                                             # "≈ $44 BILLION"
BNSF_DEBT_S = "INCL. " + usd_b(BNSF["debt"], 0) + " OF BNSF DEBT"         # "INCL. $10 BILLION OF BNSF DEBT"
BNSF_BIGGEST_S = "LARGEST IN BERKSHIRE'S HISTORY"
assert "largest acquisition in Berkshire Hathaway history" in _DOCN and BNSF_DEBT_S == "INCL. $10 BILLION OF BNSF DEBT"
BNSF_BOB = (round(BNSF["investment"] / B), round(BNSF["debt"] / B))       # 34 cobalt + 10 grey = 44 bobbins
assert BNSF_BOB == (34, 10) and sum(BNSF_BOB) == round(BNSF["deal_value"] / B) == 44
BNSF_DIV_S = usd_b(BNSF["div_2025"])                                      # "$4.4 BILLION" (2025)
BNSF_AVG_S = "5-YEAR AVERAGE " + usd_b(BNSF["div_avg5"])                  # "5-YEAR AVERAGE $4.1 BILLION"
assert (BNSF_DIV_S, BNSF_AVG_S) == ("$4.4 BILLION", "5-YEAR AVERAGE $4.1 BILLION")
BNSF_DIV_BOB = BNSF["div_2025"] / B                                       # 4.4 bobbins (the same scale)
Q_BNSF = QUOTES["bnsf"][0]                                                # "it's an all-in wager on the economic future ..."
SRC_BNSF = "BERKSHIRE HATHAWAY RELEASE · 3 NOV 2009"
SRC_BNSF_DIV = "DIVIDENDS: BERKSHIRE HATHAWAY 2025 LETTER"
# 4F Apple; the float in 2018 [BRK-2016] [BRK-2018] [BRK-2020] [SEC-13F] [BRK-AR23]
APPLE_NAME = "APPLE"
APPLE_START_S = APPLE["start"].upper()                                    # "LATE 2016"
APPLE_BN_S = "1 BILLION+ SHARES BY JULY 2018"                             # "slightly more than one billion" (split-adjusted)
APPLE_SPLIT_S = "SPLIT-ADJUSTED · 2020 LETTER"
assert APPLE_13F["2018-06-30"] > 1 * B and "early July 2018" in APPLE["bn_shares_by"]
APPLE_COST_DISP = APPROX + APPLE_COST_S                                   # "≈ $36 BILLION"
APPLE_BOB = APPLE["ye2018"][1] / B                                        # 36.04 bobbins
assert round(APPLE_BOB) == 36
APPLE_COST_NOTE = "COST AT END-2018 · 2018 LETTER"
FLOAT_BOB_2018 = FLOAT[2018] / B                                          # 123 bobbins
assert round(FLOAT_BOB_2018) == 123 and FLOAT_2018_S == "$123 BILLION"
SRC_FLOAT_2018 = "BERKSHIRE HATHAWAY 2023 ANNUAL REPORT"
PHOTO_APPLE_S = ("APPLE'S FORMER HQ", "PHOTO: CHATANI · CC BY 2.0")

# ---------------------------------------------------------------- V THE SCOREBOARD (lines 59-75)
# 5A Apple at its peak, then sold [BRK-AR23] [SEC-13F]
APPLE_2023_EXACT_S = usd_b(APPLE["value_ye2023"])                         # "$174.3 BILLION"
APPLE_MULT_S = f"{APPROX}{apple_peak_mult:.1f}×"                          # "≈ 4.8×"
assert APPLE_2023_EXACT_S == "$174.3 BILLION" and APPLE_MULT_S == "≈ 4.8×"
APPLE_BARS = (APPLE["ye2018"][1] / B, APPLE["value_ye2023"] / B)          # 36.0 vs 174.3 on one scale
APPLE_SH_UNIT = 100 * M
UNIT_APPLE_SH = "ONE BOBBIN = 100 MILLION APPLE SHARES"
APPLE_SH = (APPLE_13F["2023-09-30"], APPLE_13F["2024-09-30"])             # 915,560,382 -> 300,000,000
APPLE_SH_BOB = tuple(v / APPLE_SH_UNIT for v in APPLE_SH)                 # 9.16 -> 3.00 bobbins
APPLE_SH_S = (f"{APPLE_SH[0] / M:.1f} MILLION · 30 SEP 2023", f"{APPLE_SH[1] / M:.0f} MILLION · 30 SEP 2024")
assert APPLE_SH_S == ("915.6 MILLION · 30 SEP 2023", "300 MILLION · 30 SEP 2024")
APPLE_SOLD_S = f"−{apple_sold_2324 * 100:.0f}%"                           # "−67%"
assert APPLE_SOLD_S == "−67%"
SRC_13F = "SEC 13F FILINGS"
# 5B the $1 trillion close [REU24] [CNBC26]
T1_DATE_S = "28 AUG 2024"
T1_S = "$1 TRILLION"
T1_FIRST_S = "FIRST US COMPANY OUTSIDE OF TECH"                           # CNBC's words: "the first U.S. company outside of tech"
assert "the first U.S. company outside of tech" in _DOCN and "closed above $1 trillion for the first time" in _DOCN
T1_NOTE_S = "MARKET VALUE AT THE CLOSE"
T1_CLOSE_S = "CLASS A CLOSE " + usd(PRICE["28 Aug 2024"][0], 2)           # "CLASS A CLOSE $696,502.02"
assert T1_CLOSE_S == "CLASS A CLOSE $696,502.02" and 1.0 < mcap_aug2024 / T_ < 1.001
T1_NOW_S = "18 DEC 2026: " + MCAP_S                                        # the 1B callback mark on the gauge
SRC_T1 = "REUTERS AND CNBC · 28 AUG 2024"
GAUGE_MAX_T = 1.25                                                        # the gauge's scale: $0 ... $1.25 trillion
GAUGE_TICKS = [GAUGE_MAX_T * k / 5 for k in range(6)]                     # 0, 0.25, ... 1.25 ($ trillion)
GAUGE_LABELS = [(v, f"${v:g}T" if v else "$0") for v in GAUGE_TICKS]      # "$0", "$0.25T" ... "$1.25T"
assert [s_ for _, s_ in GAUGE_LABELS] == ["$0", "$0.25T", "$0.5T", "$0.75T", "$1T", "$1.25T"]
T1_GHOST_S = "DASHED LINE: " + MCAP_S + " · " + MCAP_NOTE.split(" · ")[1]   # the 1B callback on the gauge
assert T1_GHOST_S == "DASHED LINE: $1.2 TRILLION · AS OF 18 DEC 2026"
assert mcap_aug2024 / T_ < MCAP / T_ < GAUGE_MAX_T
# 5C the tax: 1C's plate returns [BRK-2024]
TAX_PAYMENTS_S = "FOUR PAYMENTS TO THE IRS"
assert "four payments to the IRS that totaled $26.8 billion" in _DOCN
TAX_SHARE_S = f"ABOUT {TAX_2024_SHARE_OF_US:.0%} OF ALL US CORPORATE TAX"   # "ABOUT 5% OF ALL US CORPORATE TAX"
assert TAX_SHARE_S == "ABOUT 5% OF ALL US CORPORATE TAX" and "about 5% of what all of corporate America paid" in _DOCN
TAX_RECORD_S = "A US RECORD FOR ANY COMPANY"
CHECKS_S = f"{CHECKS_2024:,}"                                             # "26,352"
CHECKS_SUM_S = f"= ${checks_2024 / B:.2f} BILLION"                        # "= $26.35 BILLION"
assert (CHECKS_S, CHECKS_SUM_S) == ("26,352", "= $26.35 BILLION")
CHECK_RULE_S = (f"ONE CHECK = {usd_m(CHECK)} · EVERY {CHECK_EVERY_MIN} MINUTES", f"ALL OF 2024 ({DAYS_2024} DAYS)")
assert CHECK_RULE_S == ("ONE CHECK = $1 MILLION · EVERY 20 MINUTES", "ALL OF 2024 (366 DAYS)")
CHECK_FRAC = checks_2024 / TAX_2024                                       # 0.983 of the tax bill
assert 0.98 < CHECK_FRAC < 0.99
STILL_SHORT_S = "STILL SHORT"
TAX_GAP_S = f"{usd_m(TAX_2024 - checks_2024)} SHORT · COMPUTED"           # "$448 MILLION SHORT · COMPUTED"
assert TAX_GAP_S == "$448 MILLION SHORT · COMPUTED"
PHOTO_TREASURY_S = ("THE US TREASURY BUILDING", "PHOTO: SUPERMAC1961 · CC BY 2.0")
# 5D the handover [BRK-PR-0505-25] [REU26] [BRK-2025]
HANDOVER_S = ("3 MAY 2025 · THE ANNUAL MEETING", "4 MAY 2025 · THE BOARD VOTES")
assert [d for d, *_ in SUCCESSION[:2]] == ["3 May 2025", "4 May 2025"]
ROSTER_OLD_S = ("WARREN E. BUFFETT", "CEO UNTIL 31 DEC 2025")
ROSTER_NEW_S = ("GREG ABEL", "CEO FROM 1 JAN 2026")
assert SUCCESSION[3][0] == "31 Dec 2025" and SUCCESSION[4][0] == "1 Jan 2026"
SRC_PR0505 = "BERKSHIRE HATHAWAY RELEASE · 5 MAY 2025"
# 5E THE SCOREBOARD: Berkshire's own table (61 rows) [BRK-2025]
TABLE_YEARS_S = f"{min(TABLE)}-{max(TABLE)}"                              # "1965-2025"
assert TABLE_YEARS_S == "1965-2025" and len(TABLE) == 61
SCORE_HEAD_S = "BERKSHIRE'S OWN TABLE · " + TABLE_YEARS_S
SCORE_KEY_S = ("BERKSHIRE · PER-SHARE MARKET VALUE", "S&P 500 · WITH DIVIDENDS")
OVERALL_ROUND_S = (f"{APPROX}{OVERALL_BRK_PCT / 1e6:.0f},000,000%", f"{APPROX}{OVERALL_SP_PCT / 1e3:.0f},000%")
assert OVERALL_ROUND_S == ("≈ 6,000,000%", "≈ 46,000%")                   # "about six million ... forty-six thousand"
OVERALL_EXACT_S = f"THE TABLE: {OVERALL_S[0]} VS {OVERALL_S[1]} · 1964-2025"
THOUSAND_DISP = (APPROX + "$61 MILLION", APPROX + "$462,000")
assert round(thousand_brk / M) == 61 and round(thousand_sp, -3) == 462_000
THOUSAND_UNIT_S = "ONE BOBBIN " + APPROX + "$462,000"                     # the index's result = one bobbin
THOUSAND_BOB = round(thousand_ratio)                                      # 132 bobbins vs 1
assert THOUSAND_BOB == 132
THOUSAND_RATIO_S = f"ONE SCALE, {THOUSAND_BOB} TO 1 · " + COMPUTED_TABLE
THOUSAND_HEAD_S = "$1,000 IN THE TABLE, 1965-2025"
BEAT_S = f"{years_beat} OF {len(TABLE)} YEARS AHEAD"                       # "40 OF 61 YEARS AHEAD"
assert BEAT_S == "40 OF 61 YEARS AHEAD"
WORST_S = {y: f"{y}: −{-TABLE[y][0]:.1f}%" for y in (1974, 2008)}         # "1974: −48.7%", "2008: −31.8%"
assert WORST_S == {1974: "1974: −48.7%", 2008: "2008: −31.8%"} and 0.45 < -TABLE[1974][0] / 100 < 0.5   # "almost half"
CAGR_LABEL_S = ("A YEAR · BERKSHIRE", "A YEAR · S&P 500")
# 5F the Class A share; the succession; line 75 (plain type only: DIED_S, SRC_PR1201)
LADDER_POINTS = ((FIRST_BUY_PRICE, PRICE_1962_S, "DEC 1962 · HIS FIRST BUY"), (PRICE_NOW, PRICE_NOW_S, "CLOSE, 18 DEC 2026"))
LADDER_RUNGS = [10 ** k for k in range(0, 7)]                             # $1 ... $1,000,000: each rung x10
assert LADDER_RUNGS[0] < FIRST_BUY_PRICE < LADDER_RUNGS[1] and LADDER_RUNGS[5] < PRICE_NOW < LADDER_RUNGS[6]
LADDER_RUNG_S = ["$1", "$10", "$100", "$1,000", "$10,000", "$100,000", "$1,000,000"]
assert LADDER_RUNG_S == [usd(v) for v in LADDER_RUNGS]
LADDER_RUNG_SHORT = ["$1", "$10", "$100", "$1K", "$10K", "$100K", "$1M"]  # the rung labels on screen (K = thousand)
assert [float(r_[1:].replace("K", "e3").replace("M", "e6")) for r_ in LADDER_RUNG_SHORT] == LADDER_RUNGS
LADDER_NOTE_S = "LOG SCALE · EACH RUNG = ×10"
PRICE_MULT_DISP = "×" + f"{price_mult_1962:,.0f}" + " · COMPUTED"         # "×115,098 · COMPUTED"
assert PRICE_MULT_DISP == "×115,098 · COMPUTED" and PRICE_MULT_S == "115,098×"
EMERITUS_S = ("18 SEP 2026", "CHAIRMAN EMERITUS", "HOWARD G. BUFFETT, CHAIRMAN")
assert SUCCESSION[6][0] == "18 Sep 2026" and "Howard G. Buffett Chairman" in SUCCESSION[6][1]
SRC_PR0918 = "BERKSHIRE HATHAWAY RELEASE · 18 SEP 2026"
DIED_PLATE_S = tuple(DIED_S.split(" · "))                                 # ("1 DEC 2026", "AGED 96"): plain type only
assert DIED_PLATE_S == ("1 DEC 2026", "AGED 96") and SRC_PR1201 == "BERKSHIRE HATHAWAY RELEASE · 1 DEC 2026"

# ======================================================================== STAGE 4 BLOCK (chapter VI + the finale, 28 Dec 2026)
# Added by stage 4 below the stage-3 block (the MODEL BLOCK and the stage 1-3 blocks and asserts are untouched). Every figure
# is computed from the blocks above or read from the research docstring (asserted against it, whitespace normalised).

# ---------------------------------------------------------------- VI WHAT TO COPY (lines 76-91)
# 6A what you can't copy (struck tapes; labels that are not line 77's words) + a callback note per tape
CANT_COPY = (("INSURANCE FLOAT", "THE ENGINE  ·  CHAPTER II"),
             ("DEALS OF " + BNSF_S, BNSF_NAME + ", 2009  ·  CHAPTER IV"),
             ("A HEAD START FROM 1965", "CONTROL IN MAY 1965, " + AGE_S + "  ·  CHAPTER I"))
assert CANT_COPY[1][0] == "DEALS OF $44 BILLION" and BNSF["deal_value"] == 44 * B
assert "Can't copy: free float, $44B deals, a 1960s" in " ".join(STORY.split()) and AGE_S == "AGED 34"
CANT_HEAD = ("BERKSHIRE'S ADVANTAGES", "NOT FOR COPYING")
# 6B the edge shrank: compound annual rates over sub-periods of Berkshire's own table (COMPUTED FROM BERKSHIRE'S TABLE)
EDGE_ROWS = (("1965-1994", "FIRST 30 YEARS", first30_brk, first30_sp),
             ("1996-2025", "LAST 30 YEARS", last30_brk, last30_sp),
             ("2016-2025", "LAST 10 YEARS", decade_brk, decade_sp))
EDGE_S = ((APPROX + f"{first30_brk * 100:.0f}%", APPROX + f"{first30_sp * 100:.0f}%"),
          (APPROX + f"{last30_brk * 100:.0f}%", APPROX + f"{last30_sp * 100:.0f}%"),
          DECADE_S)
assert EDGE_S == (("≈ 28%", "≈ 10%"), ("≈ 11%", "≈ 10%"), ("14.3%", "14.8%"))     # "about 28% ... 11% ... 10% in both"
assert len(range(1965, 1995)) == 30 and len(range(1996, 2026)) == 30 and len(range(2016, 2026)) == 10
EDGE_MAX = 30                                             # one scale for all three rows: 0 .. 30% a year
assert max(first30_brk, first30_sp, last30_brk, last30_sp, decade_brk, decade_sp) * 100 < EDGE_MAX
EDGE_HEAD = "GAIN PER YEAR  ·  " + COMPUTED_TABLE
EDGE_WON_S = "THE INDEX WON"
assert decade_sp > decade_brk
Q_SIZE = QUOTES["size"][0]                                # "a decade or two from now ... our size takes its toll."
SRC_PR1110 = "BERKSHIRE HATHAWAY RELEASE (HIS THANKSGIVING LETTER) · 10 NOV 2025"
assert "Release with Buffett's Thanksgiving letter, 10 Nov 2025" in _DOCN and Q_SIZE.endswith("our size takes its toll.")
# 6C his will (the 2013 letter; no fund brand): 90% / 10% as a split band
WILL_SPLIT = (0.90, 0.10)
assert "10% of the cash in short-term government bonds" in INDEX_WORDS and "90% in a very low-cost S&P 500" in INDEX_WORDS
assert abs(sum(WILL_SPLIT) - 1.0) < 1e-12 and "Vanguard" not in INDEX_WORDS
WILL_S = ("90%", "10%")
WILL_LABELS = (("AN S&P 500 INDEX FUND,", "LOW-COST"), ("GOVERNMENT BONDS,", "SHORT-TERM"))
WILL_HEAD = ("HIS WILL", "INSTRUCTIONS TO THE TRUSTEE")
# 6D the bet's result (pays off 4C's open loop B): the racks fill, ONE BOBBIN = $100,000 (UNIT_BET)
BET_PLUS_S = tuple("+" + s_ for s_ in BET_S)              # ("+125.8%", "+36.3%")
assert BET_PLUS_S == ("+125.8%", "+36.3%")
BET_END_S = (usd_m(bet_sp_end, 2), usd_m(bet_funds_end, 2))      # ("$2.26 MILLION", "$1.36 MILLION")
assert BET_END_S == ("$2.26 MILLION", "$1.36 MILLION")
BET_START_BOB = BET["prize"] / BET_UNIT                   # $1,000,000 each way at the start = 10 bobbins on each rack
assert BET_START_BOB == 10 and abs(bet_sp_end - 1_000_000 * (1 + BET["sp_final"])) < 1
BET_FROM_S = ("$1M BECAME " + BET_END_S[0], "AVERAGE OF THE FIVE  ·  COMPUTED")
BET_START_S = "START: $1,000,000 EACH  ·  10 BOBBINS"
BET_RESULT_HEAD = "·  THE RESULT"
# 6E his verdict (the 2017 letter page), the fees, the charity
Q_FEES = QUOTES["fees"][0]                                # "Performance comes, performance goes. Fees never falter."
FEES_S = APPROX + "2.5%"
assert BET["fees"] == "about 2.5% of assets a year" and "averaging a staggering 2 1/2% of assets or so" in _DOCN
FEES_LINES = ("THE FUNDS' FEES", "OF ASSETS, A YEAR")
GIRLS_NAME = ("GIRLS INC.", "OF OMAHA")                   # plain type, on two lines
assert "Girls Inc. of Omaha received $2,222,279 instead of $1 million" in _DOCN and GIRLS_S == "$2,222,279"
GIRLS_NOTE = "INSTEAD OF THE " + BET_PRIZE_S + " PRIZE"
# 6F the habits (labels that are not line 88's words), the two letter pages, past results and the disclaimer
HABITS = ("LOW COSTS", "CIRCLE OF COMPETENCE", "PATIENCE")
assert "circle of competence" in QUOTES["circle"][0] and "minimal fees" in QUOTES["index_1996"][0]
Q_TEN = QUOTES["ten_years"][0]
Q_FEAR = QUOTES["fearful_1986"][0]
assert Q_FEAR.startswith("we simply attempt to be fearful") and Q_TEN.endswith("ten minutes.")
PAST_ROWS = tuple(PAST_RESULTS.split(" · "))              # the two halves of PAST_RESULTS, on one baseline
assert " · ".join(PAST_ROWS) == PAST_RESULTS and len(PAST_ROWS) == 2

# ---------------------------------------------------------------- the U6 payoff (refined) and the finale
PAYOFF[6] = ("VI · WHAT TO COPY", "HIS WILL: 90% IN A LOW-COST INDEX FUND",
             "THE BET: INDEX FUND " + BET_PLUS_S[0] + ", FUNDS-OF-FUNDS " + BET_PLUS_S[1])
assert all(len(p) == 3 for p in PAYOFF.values())
END_PLATE_S = GAP_S                                       # line 92: 1A's 12.5¢ returns as a small cobalt plate
CLOSE_ROWS = (NOT_ADVICE, NOT_AFFILIATED)                 # the closing line under the mill (F.DISCLAIMER on two rows)
assert " · ".join(CLOSE_ROWS) == DISCLAIMER

if __name__ == "__main__":
    print("L031 facts OK.", MCAP_CALC)
    print("1A:", GAP_S, AGREED_S, OFFERED_S, MCAP_S, "| 1E:", BOB_1962, "| 1F:", STAKE_S, AGE_S)
    print("record:", CAGR_S, OVERALL_S, THOUSAND_S, "decade", DECADE_S, "| bet", BET_S, GIRLS_S, "| price", PRICE_NOW_S,
          PRICE_MULT_S, "| died", DIED_S)
    print("stage 2: line 73", PRICE_FLOOR_S, "| II", STRUGGLE_S, MISTAKE_2010_S, NICO_S, NICO_MIN_S, CONTRACT_S, FLOAT_BOB,
          DOUBLED_S, "| III", UNIT_SEES, SEES_BOB_S, SEES_MULT_S, GEICO_1951_S, GEICO_1980_PCT_S, COKE_PCT_COST_S, PASSED_S)
    print("stage 3: IV", GEICO_WHOLLY_S, FLOAT_JUMP_S, BET_MADE_S, BET_BOB, CRASH_SP_S, CRASH_BRK_S, BNSF_DEAL_S, BNSF_BOB,
          BNSF_DIV_S, APPLE_COST_DISP, FLOAT_2018_S, "| V", APPLE_MULT_S, APPLE_SH_S, APPLE_SOLD_S, T1_CLOSE_S, CHECKS_S,
          CHECKS_SUM_S, TAX_GAP_S, OVERALL_ROUND_S, THOUSAND_DISP, THOUSAND_BOB, BEAT_S, WORST_S, PRICE_MULT_DISP, DIED_PLATE_S)
    print("stage 4: VI", CANT_COPY[1][0], EDGE_S, WILL_S, BET_PLUS_S, BET_END_S, FEES_S, GIRLS_S, HABITS, PAST_ROWS,
          "| U6", PAYOFF[6], "| finale", END_PLATE_S, CLOSE_ROWS)
