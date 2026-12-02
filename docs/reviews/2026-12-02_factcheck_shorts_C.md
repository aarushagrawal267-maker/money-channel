# Fact-check: Shorts batch C (057, 058, 067, 071, 072): 2 Dec 2026

Independent check of every spoken and on-screen number against primary or named secondary sources. All five specs
re-run after the edits and pass their asserts (057: 104 words, 058: 104, 067: 102, 071: 101, 072: 103; every
scene has 14 words or fewer and every hook 12 or fewer). Nothing was rendered, uploaded or committed.

## Verdicts

| File | Verdict | Changes |
|---|---|---|
| 057_ipl_money | Pass (1 wording change to protect against dates) | "This year" → "In March" |
| 058_quick_commerce | Pass, no changes | - |
| 067_four_percent_rule | **Fixed** (spoken claim overstated the source) | Bengen line, stat sub, description, comments |
| 071_stock_splits | Pass (thumbnail wording made more precise) | thumbnail line |
| 072_sp500_top10 | **Fixed** (2 wrong counts in the script and on screen) | 240 → 237, 503 → 500 companies, labels |

## 057: How the IPL makes money (INR)
- ₹48,390.32 Cr for 2023-27: matches the BCCI media advisory of 15 Jun 2022 word for word ("cumulative INR 48,390.32
  crores", subject to definitive documents). ESPNcricinfo uses ₹48,390.5 Cr; both round to ₹48,390 Cr.
- ₹16,347.5 Cr for 2018-22 and "2.96 times / 196%": ESPNcricinfo; our ratio is 2.96 ("almost three times" is fine). Note:
  the new cycle has more matches (74 to 94 per season vs 60), so the price per match rose less. Not claimed, so no change.
- $6.2B: ESPNcricinfo, Wisden and Sportcal (rate in June 2022). The ~78 ₹/$ implied by the assert is plausible.
- Tata title sponsorship of ₹2,500 Cr for 2024-28: IPL/BCCI release of 20 Jan 2024, with ESPNcricinfo. Reuters gives $300M.
- RCB ₹16,660 Cr / $1.78B: United Spirits board approved it on 24 Mar 2026 (filing, reported by Outlook Business, ThePrint and
  others). ESPN and others give $1.78B. CCI approved it (Goodreturns, 1 Jul 2026: "does not mean every aspect of the takeover
  is complete"). Some outlets say the sale "completed", and one gives ₹16,706 Cr, but **I found no primary filing that
  confirms closing.** The script's "a deal valued..." wording and the description's "announced subject to approvals"
  stay correct either way.
- Lucknow ₹7,090 Cr (BCCI, Oct 2021). The 50% revenue share (ESPNcricinfo 2018) is in the description only, with its date.
- **Change:** spoken line "This year, a deal valued..." → "In March, a deal valued..." so it stays true if the video airs in 2027.

## 058: 10-minute delivery (INR)
- Instamart Q2 FY27 figures from Inc42 (22 Oct 2026) and Kotak Neo: 1,240 stores in 133 cities (+69), 130.3M orders,
  net AOV ₹506, GOV ₹9,230 Cr, NOV ₹6,594 Cr, CM -1%, adj. EBITDA -₹895 Cr (-9.7% of GOV). All match. One outlet gives
  NOV ₹6,954 Cr, but 506 × 130.3M = ₹6,593 Cr, which confirms ₹6,594 Cr.
- Blinkit (Eternal Q2 FY27, Kotak Neo / Outlook Business / YourStory): 2,751 stores (+308), NOV ₹20,940 Cr (+79.3%),
  adj. EBITDA +₹184 Cr (0.9% of NOV). All match.
- Derived figures: loss per order ₹68.7 ≈ "sixty-nine" (labelled "our calc" on screen and in the description). 2,751/1,240
  = 2.2× ("twice the stores"). 0.88% ("under a rupee per hundred"). Adjusted EBITDA excludes D&A and ESOP costs, and the
  description says so.
- Title and thumbnail ("-₹69 Lost per order") are supported and labelled. No changes.

## 067: The 4% rule (USD)
- Bengen, JFP Oct 1994. Checked against the JFP reprint text: "Assuming a minimum requirement of 30 years ... a
  first-year withdrawal of 4 percent ... should be safe. In no past case has it caused a portfolio to be exhausted
  before 33 years". **That result is for the 50/50 stock/bond chart (Fig. 1(B)).** The paper says the 75%-stock
  minimum is "a year or less" different, and 50-75% stocks is his *recommended* range. The old line said "with fifty to
  seventy-five percent stocks, it always lasted thirty-three years", which applies 33 years to 75% stocks and drops
  "at least".
  **Fixed:** "In his tests with half stocks, it always lasted at least thirty-three years." The stat sub now reads
  "50% stocks, 50% bonds". The description now says "with half stocks and half bonds, 4% never ran out in under
  33 years; he suggested 50-75% stocks".
- Trinity study (AAII Journal, Feb 1998) appears in the description only. Correct.
- Morningstar, The State of Retirement Income (3 Dec 2025, ThinkAdvisor same day): 3.9% base case, 30 years, 90%
  success, 30-50% equity, excludes Social Security. Correct. The 3.5% for 35 years (description only) comes from a
  Morningstar advisor page; I could not open the report's own table (Morningstar returns 403).
- Maths: $40,000, $41,200, $39,000 and 25× all check. The 3% inflation figure is labelled "example". The on-screen
  disclaimer is present. The title "$1 Million = $40,000 a Year?" is supported: it is the rule's first-year amount, the
  question mark is fair, and the video gives the limits.
- **Open item:** Morningstar usually publishes the next edition in early December (2025: 3 Dec). No 2027 edition had
  appeared as of 2 Dec 2026. **Recheck before this airs**; if a new rate is out, update MSTAR_RATE and the line.

## 071: Stock splits (Nvidia)
- 8-K / Q1 FY25 release (22 May 2024): 10-for-1 split, record date 6 Jun, split-adjusted trading 10 Jun, reason quote,
  dividend $0.04 → $0.10 pre-split = $0.01 post-split. All match.
- 10-Q cover (fetched from SEC EDGAR): "outstanding as of May 24, 2024, was 2.46 billion". Pro forma EPS $6.04 → $0.60.
  Both match.
- Prices (Yahoo chart API, fetched today): 7 Jun 2024 close 120.888 split-adjusted = $1,208.88; 10 Jun open 120.37.
  Both match. (Techopedia's "$120.88 open" is the adjusted prior close, not the open.)
- 2.46B × $1,208.88 = $2.97T, so "about three trillion" holds, and the script labels it as our calculation.
- **Change:** the thumbnail line "Nobody lost a cent" → "Same total value". The stock moved -0.4% between Friday's close
  and Monday's open, so a holder's value did change a little (market moves, not the split). The old line was slightly
  overstated. "Overnight" in the hook (the move was over a weekend) is loose, but fine for trading-session usage. Left as is.

## 072: S&P 500 top 10 (SPY holdings file, 30 Nov 2026)
Recomputed from `/tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/w4_C/spy_holdings_2026-11-30.xlsx`:
- The ten weights match the file exactly. JPM is 11th at 1.3507. Top-10 = **38.507%** of fund assets (38.59% of
  equities only), so "over thirty-eight percent" and 38.5% both hold.
- **Count error 1:** the file has 503 equity lines plus cash (0.1287%) plus a Hologic CVR line. With Alphabet, Fox and News
  Corp dual classes combined, that is **500 companies, not 503**. Fixed: N_COMPANIES = 500. The screen now reads "10 of
  500 companies" (still ≈2%), the pair label reads "Other 490", and the $100 line reads "≈ $61.50 → everything else"
  (the $61.50 includes cash). The description explains 503 stocks vs 500 companies.
- **Count error 2:** "Apple outweighs the 240 smallest companies". The draft's 8.0976% is actually the sum of the **239
  smallest share lines**, an off-by-one error that also counted dual classes separately. By company, the **237 smallest**
  sum to 8.0975% (< Apple 8.1448%) and the 238 smallest to 8.1593% (> Apple). Fixed in the spoken line ("two hundred
  thirty-seven"), the photo value/label, the description and all six localizations. The new assert checks both bounds.
  Scaling to index weights keeps the order the same.
- Attribution: the on-screen disclaimer and the hook sub name the SPDR S&P 500 ETF holdings. The description now says
  SPY's weights are "close to, but not exactly, the index's own". A cross-check gives S&P DJI 39.1% on 30 Sep 2026
  (secondary), which is consistent with this.
- No stock tips: "check your fund's top ten holdings" is generic.

## Sources used
BCCI advisory 15 Jun 2022 (bcci.tv); ESPNcricinfo "196%, 2, $950m" (Jun 2022); iplt20.com / ESPNcricinfo Tata 2024-28
(20 Jan 2024); Outlook Business, ThePrint, Business Today (24-25 Mar 2026), Goodreturns (1 Jul 2026) on RCB; Inc42
(22 Oct 2026) and Kotak Neo on Swiggy Q2 FY27; Kotak Neo, Outlook Business and YourStory on Eternal Q2 FY27; Bengen JFP
reprint (financialplanningassociation.org, MAR04 PDF); ThinkAdvisor (3 Dec 2025) on Morningstar; NVIDIA 10-Q (SEC
EDGAR) and Q1 FY25 release; Yahoo Finance chart API (NVDA 7-11 Jun 2024); SPY holdings xlsx (30 Nov 2026).
