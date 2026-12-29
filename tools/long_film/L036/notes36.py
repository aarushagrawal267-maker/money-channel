"""fact_notes of films/L036_scam_1992/script.json (stage 1). Asserts id / text / spoken / gap_after unchanged against the
voiced copy. python3 notes36.py [PROJECT]"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L036_scam_1992") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L036/script_voiced.json")
JC = "https://the1991project.com/sites/default/files/2023-07/1992-93%20Janakiraman%20Committee%20Reports.PDF"
IIMA = "https://iima.ac.in/sites/default/files/rnpfiles/1992-09-01jrvarma.pdf"
NOTES = [
 "NO NEW RESEARCH: every fact, figure, date and quote is from pipeline/specs/L036_scam_1992_research.py and "
 "pipeline/specs/L036_scam_1992_sources.md (built 29 Dec 2026); facts.py holds it verbatim (MODEL BLOCK) plus the film's "
 "computed strings (FILM BLOCK, asserted). The JPC report was not read: none of its findings is used.",
 "CARE: the committee's figures are 'problem exposure' (never losses / loot / stolen); Harshad Mehta named once (line 84) "
 "with court outcomes only; no living individual named (the IIM Ahmedabad researchers are 'two researchers'); institutions "
 "as the reports named them, dated; no politics, no dramatisation, no mockery; line 71: investors did nothing wrong.",
 f"Lines 1-3: Sensex closes 956.11 (25 Jan 1991) and 4,467.32 (22 Apr 1992) [JC-6] RBI Janakiraman Committee final report, "
 f"29 Apr 1993, {JC}. Computed: 4,467.32 / 956.11 = 4.67 ('almost five times'); 453 days = 14.9 months ('about fifteen "
 "months'). The tube is RBI's monthly averages [RBI-HBS-2005] Handbook of Statistics 2005, Table 189, 13 Sep 2005, "
 "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=7751 (line joins only the months given).",
 f"Line 4: 'On 23 April 1992, a news item in the Times of India made mention of a shortfall in Government securities held by "
 f"the SBI.' [JC-1] first report, 31 May 1992, {JC}. Shown only as a dated plain card (no headline, no masthead).",
 "Line 5: BSE market value end-March 1992 Rs 3,23,363 crore -> end-March 1993 Rs 1,88,146 crore = -41.8% ('about 42%') "
 "[RBI-HBS-2004] Handbook 2004, Table 100, 31 Aug 2004, https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=6664 (computed).",
 f"Lines 6-7, 17-21: G-sec market Rs 3,000-4,000 crore a day vs stock market Rs 50-200 crore a day (15x-80x, computed); about a "
 f"dozen RBI-approved brokers vs about 500 BSE brokers; money 18-20% vs badla 35-40% ('about double': 1.75x-2.2x, computed) "
 f"[IIMA-1992] IIM Ahmedabad working paper 'Securities Scam: Genesis, Mechanics and Impact', 1 Sep 1992, {IIMA}. Badla range "
 "7.8%-59.1% (25 Jan 1991 - 22 Apr 1992) [JC-6]. Buckets: one = Rs 100 crore (30-40 vs 0.5-2).",
 "Line 8 / 37-38: 'The indiscriminate use of BRs without security backing created a kind of paper money which circulated from "
 "bank to bank like a stage army of soldiers ...' [JC-6] 29 Apr 1993.",
 "Lines 10, 88-89: SEBI Act, 1992 (No. 15 of 1992) dated 4 Apr 1992, deemed in force from 30 Jan 1992 [SEBI-ACT-1992] "
 "https://www.sebi.gov.in/acts/act15ac.html ; [SEBI-ABOUT]. 23 Apr - 4 Apr = 19 days (computed): BEFORE the report.",
 "Lines 13-16: SLR 38.5% of deposits, CRR 25% of incremental deposits, '63.5 per cent of the deposits earned either no "
 "interest or interest which was considerably lower than the market rates'; PSUs raised Rs 20,700 crore of bonds 1 Apr 1986 - "
 "31 Mar 1992; the 'triple coincidence of wants' (PSUs wanting returns, bankers needing high yields) [JC-6].",
 f"Lines 22-25: ready forward = repo [IIMA-1992]; 'the bank lends against government securities just as a pawnbroker lends "
 f"against jewellery' [IIMA-1992]; 'normally a fortnight and rolled over' [JC-1] annexure, 31 May 1992.",
 "Lines 26-27: 'Thus the stage was set for an era of irregular dealings in money disguised as securities transactions.' "
 "[JC-6] 29 Apr 1993 (quoted exactly; on a RECREATION page in 1F).",
 "Lines 29-35 (PLAN): the three steps (broker-routed settlement; a cheque to a bank credited to the broker's account; the "
 "security dropped) [IIMA-1992]; BR definition [JC-6]; 'something like an IOU (I owe you securities!)' and fake BRs 'a little "
 "more than half of the total amount' [IIMA-1992]. Line 33 says 'Often' (IIMA: no delivery, or a BR, or rarely forged paper).",
 "Lines 40-43 (PLAN): Metropolitan Co-operative Bank 'less than Rs.10 crores of assets' [JC-1]; its BRs/SGL forms held by one "
 "bank Rs 575.90 crore (Rs 576 crore; > 57x, computed) [JC-2] Jul 1992; four foreign banks 67.68% of deals vs 3% of deposits "
 "(1990/91) [JC-2] ('about two-thirds'). Named on screen only as 'one small co-operative bank' / 'one large bank' / 'four "
 "foreign banks' unless a later stage needs the report's own names (CARE).",
 "Lines 45-50 (PLAN): BSE market value Rs 90,836 crore (end-Mar 1991) -> Rs 3,23,363 crore (end-Mar 1992) = 3.56x ('about three "
 "and a half times') [RBI-HBS-2004]; monthly averages Jan 1992 2,073.60 ('above 2,000': Nov-Dec 1991 not in the file, so "
 "never 'passed 2,000 in January'), Mar 1992 3,487.19, Apr 1992 4,131.01 [RBI-HBS-2005].",
 "Lines 51-54 (PLAN): over Rs 433 crore of brokers' accounts at six banks into shares, debentures, units [JC-6]; SBI's "
 "securities deals about Rs 1,000 crore (Apr 1991) -> about Rs 8,700 crore (Mar 1992) = 8.7x ('nearly ninefold') [JC-1]; Rs "
 "17,300 of Rs 48,562 crore (35.6%, 'more than a third') of SBI's 1991-92 G-sec deals through one broker [JC-6] (unnamed).",
 "Lines 56-65 (PLAN): RBI enquiries since Jan 1992; SBI asked 2 Apr 1992, gave only January's statement [JC-1]; shortfall Rs 649 "
 "crore; repaid 13-24 Apr 1992 Rs 622.72 crore ('within two weeks', 'about Rs 623 crore'); Rs 489.75 crore of it from seven "
 "NHB cheques ('nearly Rs 490 crore'); 'like a game of musical chairs ... detected only when the music stopped' [JC-6]; "
 "committee set up 30 Apr 1992 ('a week later') [JC-1].",
 "Lines 66-71 (PLAN): monthly average Apr 1992 4,131.01 -> Jul 1993 2,190.34 = -47% over 15 months [RBI-HBS-2005] (computed); "
 "exposure Rs 3,542.79 crore / Rs 3,23,363 crore = 1.1% ('about 1%') (computed); IIM Ahmedabad's 1992 view: Rs 3,500 crore 'could "
 "not have had such a drastic impact'; panic over 'tainted' shares under the Special Court ordinance [IIMA-1992] (attributed).",
 "Lines 73-77 (PLAN): 'There has been a systematic diversion of funds from the banking system to the individual accounts of "
 "certain brokers' [JC-1] 31 May 1992; total problem exposure Rs 3,542.79 crore = 1,967.84 + 1,470.12 + 104.83 [JC-2] Jul 1992; "
 "what it measures (AMOUNT_MEANS); about $1.24 billion at Rs 28.5639 per $ (FRED EXINUS, Jul 1992; dual-rate year; computed).",
 "Lines 78-79, 84-86 (PLAN): Special Court Act, 1992 (Act 27), 18 Aug 1992, deemed from 6 Jun 1992, offences 1 Apr 1991 - 6 Jun "
 "1992 [SPC-ACT-1992] https://indiankanoon.org/doc/104507346/ ; 32 CBI cases; Special Court judgment 27/28 Sep 1999 convicting "
 "Harshad Mehta in the Maruti Udyog funds case (Rs 38,97,20,000 = 'about Rs 39 crore'); died 31 Dec 2001 with the appeal "
 "pending; Supreme Court 14 Jan 2003, 2-1, conviction confirmed [SC-POPLI-2003] https://indiankanoon.org/doc/1611623/ .",
 "Lines 80-83 (PLAN): PDO records 'manually maintained' / 'not computerised'; compliance like 'a motorist's compliance with "
 "parking regulations. It was easier to park in a 'no parking' zone and pay the fine ...'; RBI 'had no inkling that banks' "
 "funds were being diverted by brokers for their stock market operations' [JC-6]; gross Rs 4,024.45 crore (screen only) [JC-6].",
 "Lines 90-95 (PLAN): from 22 Jun 1992 'following the initial recommendations of the Janakiraman Committee' no inter-bank RF in "
 "dated securities; G-sec deals through SGL; pay after the SGL form; brokers only bring parties together [RBI-REPO-1999] "
 "https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=43 ; 60 days after the report ('within two months'); SGL "
 "computerised at the Bombay PDO [JC-3] Aug 1992; 'There must be a central depository ...' [JC-6].",
 "Lines 96-99 (PLAN, 'in the years after', never 'because of'): NSE screen trading Nov 1994 [ISMR-2000]; RBI DvP since Jul "
 "1995 [RBI-DVP-2000]; clearing (NSCCL Apr 1996), NSDL / demat 1996 [ISMR-2000] [NSDL-STORY]; no new deferred positions from 2 "
 "Jul 2001 [SEBI-2001]; today's system: link to L034 (not re-explained).",
 "Lines 100-107: lessons and limits are the film's own reasoning from the facts (no figure); no advice; 'Past results do not "
 "predict future returns'. CAS = the depository's consolidated statement (L034's research).",
 "Chronology lint: after take 1 the years in `text` run 1991, 1992 | 1992 | 1992, 1993, 1999, 2001, 2003; take 6 says no "
 "year in `text` (its dates are on screen only). Take 2 has no year in text.",
 "Pronunciation test (29 Dec 2026, scratchpad/L036/names/): Sensex, ready forward, repo, SLR, bank receipt / BR, Harshad Mehta, "
 "National Housing Bank, lakh, crore, rupees, RBI, SEBI, NSE heard right by small.en and medium.en; Janakiraman heard 'John "
 "Akiraman' (the sound is right: Jaa-na-ki-raman; accepted), Maruti Udyog 'Maruti Ujog' (accepted), badla 'Bodla' (accepted).",
]
doc = json.load(open(P))
ref = json.load(open(V))
rl = {l["id"]: l for t in ref["takes"] for l in t["lines"]}
for t in doc["takes"]:
    for l in t["lines"]:
        r = rl[l["id"]]
        assert (l["text"], l["spoken"], l["gap_after"]) == (r["text"], r["spoken"], r["gap_after"]), l["id"]
doc["fact_notes"] = NOTES
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("fact_notes:", len(NOTES))
