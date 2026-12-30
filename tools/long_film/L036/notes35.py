"""Writes the fact_notes of films/L035_infosys/script.json (stage 1). Asserts the voice fields unchanged (script_voiced.json)."""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L035_infosys/script.json")
FROZEN = json.load(open("/tmp/claude-0/s/304593061043/scratchpad/L035/script_voiced.json"))
N = [
 "NEW TOPIC, NO NEW RESEARCH: every fact, figure, date and quote comes from pipeline/specs/L035_infosys_research.py and "
 "pipeline/specs/L035_infosys_sources.md (researched 29 Dec 2026; READ = opened that day, READ* = short verbatim quotes via a "
 "page tool, SECOND = second-hand, COMPUTED = arithmetic there). Its docstring, constants, derived values and asserts are "
 "copied verbatim into facts.py (the MODEL BLOCK, research lines 181-677); every spoken and on-screen number is computed in "
 "facts.py's FILM BLOCK with an assert for the rounding the narrator says.",
 "CARE (research CARE + brief): living people only through Infosys roles, dates and their own published words; no praise "
 "adjectives; no portraits (seven identical paper figures + names). No politics ('the 1991 economic reforms', 'the "
 "liberalisation that began then'). The Rs 10,000: from Sudha Murty's savings, her 2024 account; never a loan; never that it "
 "became the company (line 16: 'a start, not a fortune'). 1993 rescue: Business Today (2011) and Forbes India (2015) attributed "
 "separately (lines 41-44). The 100-share line (85-89) is computed, price only, survivorship, paired with the 2021->2026 fall. "
 "Every 'today' figure dated (FY2025-26; quarter to Sep 2026; 28 Dec 2026). Nasdaq wording as the 20-F (line 69). No advice; "
 "not affiliated with Infosys; no logos. The 2017 dispute is left out (the film never claims Infosys was flawless).",
 "Lines 1-3 (hook): [BT-SUDHA-2024] Business Today, 15 Mar 2024: 'Murty gave Rs 10,000 to her husband from the Rs 10,250 she "
 "had'; https://www.businesstoday.in/latest/corporate/story/only-investment-i-have-done-is-rs-10000-sudha-murty-says-took-a-little-bit-of-risk-on-narayana-murthy-421600-2024-03-15 . "
 "[INF-FY26] Infosys results, 23 Apr 2026: FY2025-26 revenue Rs 1,78,650 crore (Ind-AS), $20,158M (IFRS). COMPUTED: "
 "1,78,650 crore / (365 x 24 x 3600) = Rs 56,650 a second; Rs 10,000 / 56,650 = 0.1765 s -> 'under a fifth of a second', "
 "0.18 s on screen (facts.seconds_per_seed, asserted 0.17-0.18). WHILE YOU WATCH = whole Rs 10,000 steps at that average "
 "(facts.watch_rs). [INF-20F] 20-F FY2026 (15 Jun 2026): 328,594 employees at 31 Mar 2026; 7 founders [INF-F1-1999]; "
 "328,594 / 7 = 46,942 (asserted). The dot field: 640 x 514 cells, 366 left empty = 328,594 dots (TRUE_SCALE).",
 "Line 4: [KW-2001] Knowledge at Wharton, 23 May 2001 (Murthy's talk of 20 May 2001): 'It took us a year to obtain a telephone "
 "connection, two years to get a license to import a computer'; https://knowledge.wharton.upenn.edu/article/infosys-murthy-sharing-a-simple-yet-powerful-vision/",
 "Lines 6-9 (open loops): 1990 - 1981 = 9 ('nine years in'); the 1993 issue 'almost bombed' [BT-IPO-2011]; 'around 270 "
 "dollar-equivalent millionaires in our workforce' (letter to shareholders, 11 Apr 2000) [INF-AR2000]; founders 'not eligible' "
 "(1999 prospectus) and 'voluntarily excluded themselves from the 1994 Stock Offer Plan, the 1998 ... and the 1999 ... Plan' "
 "(AR 2000-01) [INF-AR2001].",
 "Lines 10-11: [INF-20F] 'We were incorporated on July 2, 1981, in Pune, Maharashtra, India, as Infosys Consultants Private "
 "Limited'; founders as named in the 1999 prospectus [INF-F1-1999] (N. R. Narayana Murthy, Nandan M. Nilekani, N. S. Raghavan, "
 "S. Gopalakrishnan, K. Dinesh, S. D. Shibulal); Ashok Arora from later lists (SECOND; name only, 'seventh co-founder', no other "
 "claim). 2 Jul 1981 was a Thursday (not shown).",
 "Lines 12-16: [BT-SUDHA-2024] her account: Rs 10,250 had, Rs 10,000 given; 'I took a little bit of risk.' and 'I assumed I will "
 "write off whether he succeeds or not' (line 15 paraphrases the second in the third person; screen: write-off? · HER WORDS, "
 "2024). 10,000 / 10,250 = 97.6% (asserted); 41 squares of Rs 250 (40 = Rs 10,000; 1 = Rs 250 left, arithmetic). COMPUTED: "
 "10,000 / 8.9065 (FRED EXINUS, Jul 1981 average) = $1,123 -> 'about eleven hundred dollars at the time' (LEFT_OUT: never "
 "Infosys's 'US$250', never 'loan').",
 "Lines 18-23 (planned II): [INF-AR2000] Murthy's note 'Adieu, NSR' (11 Apr 2000): N. S. Raghavan 'was employee Number One'; "
 "'the first ever chauffeur of an Infosys vehicle - a rented Vespa scooter - ferrying me ... across the streets of Bangalore "
 "during 1983!' (so 'by 1983 ... Bengaluru'); roles in the 1999 prospectus [INF-F1-1999]: Nilekani in the US 1981-87 on "
 "marketing; Dinesh US projects 1981-90; Shibulal US projects 1981-91 ('about a decade'). [CW-2006] Computerworld, 1 Aug 2006: "
 "'We collected advances from our customers, and that is how we managed'.",
 "Lines 24-28: [KW-2001] a year for a telephone connection, two years for a computer import licence, about 15 days for foreign "
 "currency (PARAPHRASE of the same sentence); 'Thus, the first ten years of our marathon seemed interminable and frustrating.'; "
 "'Although we managed to keep our heads above water, we were floundering.'",
 "Lines 29-33: [FI-1990-2009] Forbes India (Mitu Jayashankar), 5 Jun 2009: 'in 1990, when all the other founders wanted to sell "
 "out to an external investor for $1 million,' Murthy 'offered to buy them out even though he didn't have the money in his "
 "hand' (Forbes India's account, attributed in the voice); Business Standard 2011 agrees (SECOND). https://www.forbesindia.com/article/boardroom/what-will-infy-do-after-they-are-gone/1032/1",
 "Lines 35-37: [KW-2001] 'The lifeboat that rescued Infosys arrived in 1991 with the advent of Indian economic reforms' "
 "(excerpt); [INF-20F] 'We have also benefited from the liberalization and deregulation of the Indian economy ... since 1991' "
 "(the voice names no government).",
 "Lines 38-47: [INF-20F] IPO 'in February 1993', listed 'in June 1993'; [BT-IPO-2011] Business Today, 9 Jan 2011: 'The Rs 95 per "
 "share issue (Rs 10 plus a premium of Rs 85) almost bombed.'; 'Investors clearly perceived the premium too high for an obscure "
 "company.'; 'scraped through after investment banker Morgan Stanley picked up 13 per cent of the company's equity'; "
 "https://www.businesstoday.in/magazine/focus/story/year-1993-round-up-20966-2011-01-03 . [FI-ENAM-2015] Forbes India, 2 Feb "
 "2015 (Nemish Shah's account): 'it was Enam that took Infosys public in 1993'; 'the issue was undersubscribed and his team and "
 "he had to convince a lot of people to invest'. COMPUTED: 95 / 30.0421 (FRED, Feb 1993) = $3.16 ('about three dollars'). "
 "[INF-F1-1999] 'approximately $4.4 million in gross aggregate proceeds' x 30.0421 = Rs 13.2 crore (COMPUTED; 'around thirteen "
 "crore'). 100 x 95 = Rs 9,500.",
 "Line 48: [INF-F1-1999] HQ 'a 160,000 square foot building located on approximately five acres ... in Electronics City. The "
 "Company acquired the land from the State of Karnataka in 1993' (the voice: 'acquired land ... about five acres').",
 "Lines 50-61: [INF-AR2000] 'Global Delivery Model'; [INF-20F-2004] 'we divide projects into components that we execute "
 "simultaneously at the client site and at our development centers in India and around the world'; 68.1% of billed person "
 "months in Indian centres in FY2004 ('about two thirds', FY2004 on screen); [INF-20F-1999] 82.0% of FY1999 revenue from North "
 "America; [INF-F1-1999] revenue FY1994 $9.534M (unaudited, restated) -> FY1998 $68.33M; IT professionals 'approximately 480 to "
 "approximately 2,200'; FY1999 $120.955M; Y2K 23.3% of FY1998 revenue -> 6.3% in FY2000 [INF-AR2000]. Years that would step "
 "back (FY1998, FY1999, FY2004) are on screen only.",
 "Lines 63-67: [INF-F1-1999] 'In 1994, the Company established the ESOP, one of the first employee stock option plans in India'; "
 "purchase price 'Rs.100' per share, 'substantially below the market price', 'five-year vesting'; 'Founders of the Company are "
 "not eligible'; 'one of the first public Indian companies to adopt U.S. GAAP reporting in fiscal 1995 and quarterly audited "
 "Indian financial statements in fiscal 1998' (never 'the first').",
 "Lines 68-70: [INF-20F] ADSs began trading on Nasdaq on 11 Mar 1999; [INF-20F-1999] 'the first India-registered company to be "
 "listed on a stock exchange in the United States' (spoken exactly); 2.07M ADSs, $70.38M ('about seventy million'); $34 per ADS "
 "[INF-F1-1999]; March 1999 low $37.375 > $34 ('never traded below its offer price that month').",
 "Lines 71-75: [INF-AR2000] letter of 11 Apr 2000 (Nilekani and Murthy): 'Our stock offer plan, driven by a desire to share wealth "
 "with our highly driven workforce, was and continues to be a huge success - we have around 270 dollar-equivalent millionaires "
 "in our workforce today and our attrition rate, at 9.2% for fiscal 2000, ...'. [INF-AR2001] 9,767 of 9,831 employees offered "
 "options (99.3% -> '99 of every 100'); founders 'voluntarily excluded themselves' from the 1994, 1998 and 1999 plans ('all "
 "three plans'; 'the founders on its board' = 'the executive directors who are also founders').",
 "Lines 76-78: [INF-20F-2004] revenue $1,062.6M in FY2004 (past $1 billion); 2004 - 1981 = 23 years (asserted); 'a one-time "
 "incentive payment to employees on the company achieving one billion dollars in revenues', provision of about $23.0M. "
 "2026 - 2004 = 22 ('more than twenty years on').",
 "Lines 79-84: [BT-100B-2021] Business Today, 24 Aug 2021: market cap $100 billion, the fourth Indian firm. [INF-FY26] FY2025-26 "
 "revenue Rs 1,78,650 crore = 1.79 lakh crore ('nearly one point eight'), $20,158M ('$20.2 billion'); profit Rs 29,474 crore "
 "('about Rs 29,500 crore'). [INF-Q2FY27] 23 Oct 2026: FY27 guidance cut to 1%-2% (constant currency; 'this financial year' = "
 "FY2026-27, current at air). COMPUTED: 4,055,591,723 shares x Rs 1,093.30 (NSE close 28 Dec 2026) = Rs 4.43 lakh crore; / "
 "Rs 93.50 per $ (ECB cross, 28 Dec 2026) = $47.4B < half of $100B.",
 "Lines 85-89: COMPUTED (facts.ipo_lot_today): 100 shares x 2 (FY1994 bonus, SECOND-HAND via Infosys FAQ, corroborated by BT "
 "2011) x 2 (Oct 1997) x 2 (Mar 1999) x 2 (split, Feb 2000) x 4 (Jul 2004) x 2 (Jul 2006) x 2 (Dec 2014) x 2 (Jun 2015) x 2 "
 "(Sep 2018) = 1,02,400; x Rs 1,093.30 = Rs 11.2 crore, price only (no dividends, buybacks, taxes or costs), nominal. "
 "Survivorship: 'most 1993 IPOs did not do this' (CARE). Rs 1,689.80 (16 Jan 2026, BT 13 Feb 2026) -> Rs 1,093.30 (28 Dec "
 "2026) = -35%.",
 "Lines 90-99 (lessons and limits): the research STORY's lessons (share ownership; patience: 1993 - 1981 = 12, 2004 - 1981 = 23; "
 "open books; sell a skill to a bigger market) and limits (timing: the 1991 reforms, Y2K, the internet boom; survivorship; "
 "nominal; past returns). On screen in VI: PAST RETURNS DO NOT PREDICT FUTURE RETURNS · FOR EDUCATION ONLY · NOT FINANCIAL "
 "ADVICE · NOT AFFILIATED WITH INFOSYS.",
 "Chronology lint: after take 1 the years in `text` are 1983, 1987, 1990, 1991 | 1991, 1993, 1993 | 1994 | 1994, 1995, 1998, "
 "1999, 2000, 2001, 2004 | 2021, 2026, 2026; years that would step back are on screen only.",
 "Pronunciation test (scratchpad/L035/names/name_test.log, small.en + medium.en, beam 5): Infosys, Pune, Narayana Murthy, "
 "Nandan Nilekani, N. S. Raghavan, Gopalakrishnan, Dinesh, Ashok Arora, Bengaluru, Nasdaq, lakh, crore, rupees, ESOP all heard "
 "right; 'Murty' written 'Murti', 'Nilekani' 'Nilakani', 'Shibulal' 'Sibhulal / Sivulal', 'Electronics City' 'Electronic City' "
 "(accepted by sound). 'one lakh seventy-eight thousand six hundred and fifty crore rupees' voiced cleanly, but line 80 says "
 "'nearly one point eight lakh crore rupees' (shorter) with the exact figure on screen. 'ESOP' is not spoken (the voice says "
 "'employee stock option plans').",
 "LEFT OUT (research LEFT_OUT and brief): 'US$250'; 'loan'; the tin / gold folklore; the Matunga / Jayanagar houses; head-counts "
 "at the 1990 meeting; 'Morgan Stanley Asset Management', 'bailed out'; the Rs 145 opening price; FY1993 revenue; aggregator "
 "IPO-lot values; India Today's crorepati counts; 'first Indian company on Nasdaq'; the 70-hour remark; the 2017 dispute; any "
 "market-cap rank after 13 Feb 2026; inflation-adjusted Rs.",
]
doc = json.load(open(P))
fro = {l["id"]: l for t in FROZEN["takes"] for l in t["lines"]}
for t in doc["takes"]:
    for l in t["lines"]:
        f = fro[l["id"]]
        assert (l["text"], l["spoken"], l["gap_after"]) == (f["text"], f["spoken"], f["gap_after"]), l["id"]
doc["fact_notes"] = N
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print(len(N), "fact notes")
