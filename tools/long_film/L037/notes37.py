"""fact_notes of films/L037_retirement_number/script.json (stage 1). Asserts text / spoken / gap unchanged against the
voiced copy. Later stages may append notes (never remove)."""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L037_retirement_number") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L037/script_voiced.json")
N = [
 "NO NEW RESEARCH: every figure, date and quote comes from pipeline/specs/L037_retirement_number_research.py and "
 "L037_retirement_number_sources.md (researched 30 Dec 2026); facts.py holds its MODEL BLOCK verbatim and asserts every "
 "rounding the narrator says (FILM BLOCK).",
 "CARE (research file): no advice for any person; no product / fund / annuity / insurer / broker / advisory firm named as a "
 "recommendation; Morningstar a research source only; Ravi Saraogi only as the studies' author (never his firm); every "
 "Rs / $ projection labelled ILLUSTRATION with its assumptions; research numbers attributed and dated (Morningstar's "
 "publication month on screen); quotes exact or paraphrased; no fear-mongering; India's 'long tail', not 'longer "
 "retirements'; $ and Rs are separate example households (never converted). NOT_ADVICE + PAST_RESULTS on screen "
 "throughout (items.Disclaimer).",
 "Lines 1-6 (hook) [TRUE_SCALE 'HOOK: 25x vs 33x (Rs)']: Rs 50,000 a month = Rs 6 lakh a year (SPEND_IN, ILLUSTRATION); "
 "25 x Rs 6 lakh = Rs 1.5 crore (POT_IN[0.04]); $40,000 x 25 = $1,000,000 (POT_US[0.04], the 099 Short's example "
 "household); 33.33 x Rs 6 lakh = Rs 2 crore (POT_IN[0.03]: 3% = the low end of Raju & Saraogi's 2024 range 3-3.5%, "
 "READ* via Business Today 21 Jul 2025 [BT-SWR-2025]); 3.5% = 28.6x (tick); gap Rs 50 lakh (GAP_IN_25_33). 'Studies of "
 "India suggest as much as thirty-three' = the range's far end, not a single answer.",
 "Lines 8-10 (open loops): A 'which years almost broke it' -> III (the late-1960s starts: Bengen's 1966, 33 years; "
 "Morningstar's 1966 inflation >25% in 5 years); B 'one researcher's number for India is lower than 4%' -> V (Saraogi "
 "2022, Raju & Saraogi 2024); C 'three things matter more than the number' -> VI (flexibility, other income, guaranteed "
 "income: concepts, LEVERS).",
 "Lines 11-21 [BENGEN-1994] William P. Bengen, 'Determining Withdrawal Rates Using Historical Data', Journal of Financial "
 "Planning, Oct 1994 (Vol. 7, No. 4, p. 171), READ in the Journal's reprint (Mar 2004): "
 "https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf "
 ". 51 start years from 1 Jan 1926 (1926-1976); 50% common stocks / 50% intermediate-term Treasury notes, rebalanced; "
 "Ibbotson 1992 Yearbook data (US returns and inflation); year 1 = 4% of the starting pot, then last year's withdrawal "
 "plus inflation (quote 'how', shown on a RECREATION page); 'In no past case ... exhausted before 33 years' (50/50); "
 "worst start 1966 (33 years); 4.25% 'could exhaust a portfolio in as little as 28 years'; 3% 'absolutely safe' (to the "
 "extent history is a guide) (quote on a RECREATION slip). 40 of 51 start years reached the 50-year chart cap at 50/50; "
 "the other 10 heights are NOT in the text (1E draws them as a pale 33-50 band, SORTED BY RESULT, and says so). Do not "
 "reuse the 099 Short's 'pp. 14-24' (that is Bierwirth's article).",
 "Lines 22-24 [TRINITY-1998] Cooley, Hubbard, Walz (Trinity University), AAII Journal, Feb 1998: 4%, 50/50, 30 years "
 "'survived 95% of the 30-year periods' (1926-1995) - READ* via [AAII-2008] (Reichenstein, AAII Journal, Jul 2008) and "
 "[PFAU-2015] (Pfau, JFP Aug 2015: a count of past periods, not a 95% chance for today; line 24). The aaii.com article "
 "itself was NOT opened (403). The grid in 1F is their 1999 update [TRINITY-1999] (Financial Counseling and Planning "
 "10(1), READ: https://everywhereonce.com/wp-content/uploads/2011/10/trinity-study1.pdf): Table 2, inflation-adjusted "
 "monthly withdrawals, 1926-1997, 43 overlapping 30-year periods; 4% column 98 / 100 / 95 / 74 / 19. 'In 1998' is the "
 "Feb 1998 issue.",
 "Lines 26-40 (II, COMPUTED, steady-return arithmetic, ILLUSTRATION): 1 / 0.04 = 25; 1 / 0.035 = 28.6 ('about "
 "twenty-nine'); 1 / 0.03 = 33.3; returns = inflation -> 25x lasts exactly 25.0 years (LASTS_ZERO_REAL_4); to last 30 "
 "years a steady real return of +1.31% ('about 1.3%', REAL_NEEDED[0.04]); $1M, $40,000 + 3% a year: steady 4% return "
 "(1 point above) 28.5 years, 5% (2 points) 33.6 years ('about thirty-three and a half', LASTS_US); 3% lasts 30 years "
 "down to a real return of -0.71% (REAL_NEEDED[0.03]).",
 "Lines 41-58 (III): [TRUE_SCALE 'Two retirees'] ILLUSTRATION, not real data: $1M each, $40,000 then +3% a year, the same "
 "30 returns (-20%, -10%, -6%, then +8% x 27; average 6.0%; x5.41 either way without withdrawals) in opposite order: "
 "bad first -> runs out in year 23 ($62,445 left vs $76,644 needed); bad last -> $1,832,733 after 30 years ('about one "
 "point eight million'). [BENGEN-1994] 'The logical fallacy ... assuming that average returns and average inflation rates "
 "are a sound basis ...'. [MSTAR-2025] Morningstar, The State of Retirement Income: 2025 (3 Dec 2025), READ: 'nearly 70% "
 "of these failures involved trials in which the retiree's investments had lost value by the end of year 5'; after gains "
 "in the first five years 'only about a 4% chance' of later depletion; a retiree from the start of 1966 had 'a cumulative "
 "inflation rate of more than 25% in the first five years'. Bengen's worst start year = 1966 (33 years at 4%, 50/50).",
 "Lines 59-71 (IV) [MSTAR-2023/2024/2025] READ (PDFs): 3.3% (2021), 3.8% (2022), 4.0% (13 Nov 2023), 3.7% (11 Dec 2024), "
 "3.9% (3 Dec 2025, 'for 2026'); [MSTAR-2026] 4.1% (8 Dec 2026, '2027' report) READ* via Bloomberg / WealthManagement.com "
 "8 Dec 2026 ('a record for the annual report', 40% stocks, 30 years); base case: 90% chance (900 of 1,000 paths), 30 "
 "years, no taxes or fees. Why: higher bond yields up (2023, 2026: 10-year 4.15% -> 5.01% during 2026), higher equity "
 "valuations down (2024). Dec 2025 report: 1% fees on 60/40 -> 3.4% (vs the 3.9% base: the research file's CARE wording); "
 "35 years -> 3.5%. [MONEY-2025] Bengen 4.7% with more asset classes (Money.com, 15 Aug 2025). [PFAU-2010] Pfau, JFP Dec "
 "2010: 17 countries, 109 years; 4% 'safe' in only 4 of 17; 'the United States enjoyed a particularly favorable climate'. "
 "India was not in Pfau's sample. Morningstar 2021-22 dates / mixes are SECOND (not on screen as fact).",
 "Lines 72-86 (V): [WB-CPI] World Bank FP.CPI.TOTL.ZG (16 Dec 2026), READ: India 2000-2024 geometric average 6.06% "
 "('about 6.1%'), US 2.56% ('about 2.6%'); 'twenty-five recent years' = 2000-2024 (on screen). ILLUSTRATION rates 6% "
 "(India) and 3% (US): Rs 50,000 a month -> Rs 2,70,919 by year 30 ('about 2.7 lakh'); $40,000 -> $94,263 ('about "
 "ninety-four thousand'). Worked example (steady 7%, 6% inflation, no tax or fees): Rs 1.5 crore at 4%: 28 full years, "
 "runs out in year 29 (age 88); Rs 2 crore at 3%: Rs 3.23 crore at 90 (rupees of then) = Rs 56 lakh deflated at 6%. "
 "[BT-SWR-2025] Business Today, 21 Jul 2025 (READ*) on Ravi Saraogi's 2022 study ('in nearly one-third of cases, a 4% "
 "withdrawal led to premature portfolio depletion', Monte Carlo) and the 2024 follow-up with Rajan Raju ('a safer "
 "withdrawal range of 3% to 3.5%'); SSRN working papers NOT opened; Saraogi's 2022 '3% / 2.6%' is SECOND (not used). "
 "[SRS-2016-20] life expectancy at 60: 18.3 years; l85 / l60 = 20,364 / 79,348 = 25.7% ('about one in four'); couple "
 "(a man and a woman, both 60): 1 - (1 - 17,528/76,784)(1 - 23,592/82,091) = 45% ('close to a coin flip'; ASSUMES "
 "independent lives: labelled). [WHO-GHE] 2023: India 18.8, US 23.3 at 60 (so NOT 'longer retirements' in India). "
 "[BT-EPS-2025] Business Today / PTI, 23 Aug 2025: 8.15 million EPS-95 pensioners (31 Mar 2025), 4.915 million under "
 "Rs 1,500 a month = 60% ('more than half'; the article's own 'nearly half' is wrong).",
 "Lines 87-107 (VI): [BENGEN-1994] the 1929 retiree who cut the 1930 withdrawal 'by only 5 percent' had 20% more wealth "
 "by 1949 ('twenty years later' from the 1929 start); 'it does not depend on the fickle performance of markets, but on "
 "factors the client controls completely: his spending' (line 92 paraphrases). [MSTAR-2025] flexible methods: 'two of "
 "which lifted the starting safe withdrawal rate to 5.7%' (with more year-to-year swings); Social Security 'paychecks "
 "include an annual cost-of-living adjustment'. COMPUTED: Rs 1 lakh a year x 25 = Rs 25 lakh; $10,000 x 25 = $250,000. "
 "Guaranteed income (pensions, annuities) = concepts only: no product, insurer or rate. Lessons = the research file's "
 "STORY 'USABLE' list; limits = its CARE 'HONEST LIMITS'.",
 "Chronology lint (make_beats reads any 4-digit 1000-2099 number in `text` as a year): take 1 (exempt) 1994, 1926, 1966, "
 "1998; take 4: 2021, 2026; every other take has NO year in `text` (their dates are on screen only: Saraogi 2022, Raju & "
 "Saraogi 2024, 1929 / 1949, 2000-2024, Mar 2025). Never put a year in `text` (the voice is frozen anyway).",
 "Rule 5 (show a phrase one way): typed labels never repeat 3+ consecutive spoken words (rule437.py). Accepted exceptions "
 "(chapter 1): the title question HOW MUCH DO YOU NEED / TO RETIRE? at frame 0 (line 1 says it: the hook), and the "
 "RECREATION pages' exact quotes (1D line 16, 1E line 21).",
 "Pronunciation test (30 Dec 2026, tools/long_film/L037/name_test37.py, scratchpad/L037/names/name_test.log; Chatterbox, "
 "Whisper small.en + medium.en beam 5): Bengen, Trinity, Morningstar, lakh, crore, rupees, annuity, sequence of returns, "
 "guardrails, 'E P S ninety-five', Treasury notes, Rajan Raju heard right; Saraogi heard 'Sarahouhi / Saruhogi' "
 "(Sa-ra-o-gi: the sound is right, accepted); the possessive 'Bengen's' was heard 'Bangan's', so the script avoids it.",
]
doc = json.load(open(P))
ref = json.load(open(V))
rl = {l["id"]: l for t in ref["takes"] for l in t["lines"]}
for t in doc["takes"]:
    for l in t["lines"]:
        r = rl[l["id"]]
        assert (l["text"], l["spoken"], l["gap_after"]) == (r["text"], r["spoken"], r["gap_after"]), l["id"]
doc["fact_notes"] = N
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("fact_notes:", len(N))
