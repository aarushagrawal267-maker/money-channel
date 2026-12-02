# Fact-check: Shorts batch D (068, 069, 070, 073, 074)

Date: 2026-12-02. Reviewer: independent fact-check (Morgan, financial analyst agent).
Method: every sourced figure was checked against the primary source where it could be fetched (Cox/KBB, KBB depreciation page, CFPB newsroom and Ask CFPB, eCFR text via Cornell LII, FTC blog + full FTC staff report PDF, FTC press release, IRS.gov, Crossref for the journal citation). All five specs were re-run before and after the edits. The avalanche/snowball simulation and the side-hustle tax example were rebuilt independently, in a separate script using Decimal arithmetic. All asserts pass, every scene is 14 words or fewer, and the hooks are 12 words or fewer.

| File | Verdict | Words (before → after) |
|---|---|---|
| 068_car_depreciation | FIXED (hook wording) | 102 → 102 |
| 069_payday_loans | FIXED (one word) | 104 → 105 |
| 070_avalanche_vs_snowball | PASS, no changes | 100 → 100 |
| 073_online_income_ads | FIXED (hook scope + label) | 102 → 103 |
| 074_side_hustle_tax | FIXED (3 lines, 2 labels, description) | 101 → 103 |

No numbers changed. 068, 069, 073 and 074 need re-rendering and a new voice check because spoken lines changed. 070's JSON was regenerated but did not change.

---

## 068 Car depreciation: "How Much Value Does a New Car Lose? About $14,000"

| Claim | Source | Result |
|---|---|---|
| Average new-vehicle ATP $51,109, Oct 2026, record | Cox Automotive "Oct 2026 ATP report", published Nov 10, 2026 | Match |
| Residual 84/72/61/52/45% after years 1–5 | kbb.com/car-depreciation table (16/12/11/9/7% per year) | Match |
| "about 30% over the first 2 years" (KBB text) vs 28% from table | same page | Consistent. The page's FAQ also says "20% or more" in year 1 and 55–60% over 5 years, so the table is the conservative reading, as the spec notes |
| $42,932 / $36,798 / 2-yr loss $14,310 / yr-1 loss $8,177 / yr-3 $5,622 / yr-5 $3,578 | computed | Re-run OK |

Title and thumbnail: "$14.3K, gone in 2 years" is the average applied to the average price, and the description labels it as an example. Supported.

Change:
1. Hook: "A new car sheds fourteen thousand dollars in two years. Here's why." changed to "**The average** new car **loses** fourteen thousand in two years. Here's **how**." The old line stated a fixed loss for *any* new car. Losses vary a lot by model (the disclaimer says so). Also, the video shows how the curve works, not why cars lose value, so "how" fits better.

Note (no change): "buy two or three years old, then keep it longer" is general consumer guidance, not a product endorsement. Used-car loan rates are usually higher than new-car rates, but that does not change the depreciation point.

## 069 Payday loans: "Payday Loan APR: Why a $15 Fee Is 391%"

| Claim | Source | Result |
|---|---|---|
| Median fee $15 per $100, 14-day term, 391% APR | CFPB 2013 white paper / "Payday Loans: Highlights from CFPB Research"; CFPB 2013 press release ("APR of 391 percent") | Match. 15% × 365/14 = 391.07% |
| "Four out of five payday loans are rolled over or renewed within 14 days" | CFPB press release, Mar 25, 2014 (12M+ storefront loans, 12 months) | Match |
| Initial loan + six renewals → fees exceed the loan | same press release ("consumers who take out an initial loan and six renewals will have paid more in fees than the original loan amount") | Match. The $400 × 7 rounds = $420 example follows from it |
| PALs: no rollovers; PALs I up to $1,000, PALs II up to $2,000 | 12 CFR 701.21(c)(7)(iii)–(iv) | Match (the rule allows a fee-free term extension, which is not a rollover) |

Minor: the comment says "30 states", but the press release page does not give a state count. This is a comment only and is not spoken or shown.

Change:
1. "Credit union payday alternative loans can't be rolled over." changed to "**Federal** credit union payday alternative loans can't be rolled over." The rule binds federal credit unions only. The word count is now 105, the upper limit.

Context (no change): the CFPB data is from 2013–14. CFPB consumer pages still use the $15/two-week example ("almost 400 percent"), and the description dates every source. State rules vary, and the disclaimer covers this.

## 070 Avalanche vs snowball: "Debt Snowball vs Avalanche: Which One Costs Less?"

Simulation, re-implemented independently:
- Avalanche: 27 months, $3,302.48 interest. Payoffs: card month 24, personal loan month 24, car month 27.
- Snowball: 28 months, $4,302.96 interest. Payoffs: personal loan month 7, car month 18, card month 28.
- Difference: $1,000.48.

The results match the spec exactly. The month-1 minimums are $580 against an $800 budget, so the budget covers the minimums.

Citation verified via Crossref: Gal, D. & McShane, B. B. (2012), "Can Small Victories Help Win the War? Evidence from Consumer Debt Management", JMR 49(4): 487–501. Both authors were at Kellogg, Northwestern, at the time. The paper found that closing accounts, regardless of their balances, predicted eliminating all the debt. The script says "linked", which correctly frames it as a correlation.

Title, thumbnail and hook: "$1,000" is labelled "our example" on frame 0 and in the description. "Which one costs less?" is answered correctly. With the same fixed budget, the avalanche minimizes interest. **PASS, no changes.**

Sensitivity note: the $1,000 gap depends on the example. It comes from a 24% card that is also the largest balance. With smaller rate spreads the gap shrinks. The script never generalizes the figure, so this is fine.

## 073 Online income ads: "Make $10K a Month Online? What FTC Data Shows"

| Claim | Source | Result |
|---|---|---|
| 70 MLM income disclosure statements | FTC Business Blog, Sept 4, 2024 + staff report | Match |
| Most participants made $1,000 or less a year, "less than $84 per month" | same. Report: "the vast majority received $1,000 or less per year—that is, less than $84 per month" | Match. The report computed this for the 33 disclosures where it was calculable, and the FTC blog presents it as the overall finding, so it is fair |
| "before expenses" | Report §V: "None of the 70 income disclosure statements provides income figures that take into account all expenses"; income is defined "without accounting for expenses" | Supported |
| "at least 17 … most made nothing" | Blog: "In at least 17 MLMs, most participants didn't make any money at all" (report: 17 of 27 calculable disclosures, more than 50% at $0) | Match |
| $750.6M reported lost to business & job opportunities, 2024 | FTC press release, Mar 10, 2025 | Match |

Changes:
1. Hook: "Ten thousand a month online? Regulators found most made under eighty-four." changed to "Ten thousand a month? Regulators found most **M-L-M participants** made under eighty-four." The old hook applied MLM-only data to everyone chasing online income. The new hook names the data's scope in the first line.
2. Frame-0 label: "most MLM **sellers**" changed to "most MLM **participants**". The FTC says "participants", and many participants are buyers, not sellers.

Flag: the title "What FTC Data Shows" is acceptable because both FTC datasets are cited and the description states the MLM scope. A tighter alternative is "Make $10K a Month Online? What FTC MLM Data Shows" (49 characters). Left for the SEO owner to decide. **Voice check: confirm Kokoro says "M-L-M" as letters.**

## 074 Side-hustle tax: "How Much Tax Do You Pay on a Side Hustle? (US)"

| Claim | Source | Result |
|---|---|---|
| SE tax 15.3% = 12.4% + 2.9% | IRS, Self-employment tax page | Match |
| Applies to 92.35% of net earnings | IRS Topic 554 / Schedule SE | Match |
| $400 threshold (net earnings from SE) | IRS page | Match |
| Half of SE tax deductible | IRS ("employer-equivalent portion") | Match |
| 2026 SS wage base $184,500 | IRS page / SSA | Match |
| Estimated tax if you expect to owe ≥ $1,000 after withholding and refundable credits; withholding can cover it instead | IRS Estimated tax FAQ | Match. Nuance added to the description |
| Q4 2026 payment due Jan 15, 2027 (a Friday) | 1040-ES 2026 | Match |
| 12% single bracket to ~$50K (2026: $50,400) | Rev. Proc. 2025-32 | Match |
| 20% QBI deduction, permanent under P.L. 119-21 | IRC 199A as amended | Match |

Math, recomputed independently:
- SE tax: $10,000 × 0.9235 × 0.153 = $1,412.96.
- Taxable addition: $10,000 − $706.48 (half SE) − $1,858.70 (QBI on $9,293.52) = $7,434.82.
- Income tax at 12%: $892.18.
- Total: $2,305.13, which is 23.1% of profit. In the 22% bracket the total is about 30%.

Changes:
1. "It applies once self-employment earnings reach four hundred dollars a year." changed to "**Self-employment tax** applies once **net** earnings reach four hundred dollars a year." The line came right after the income-tax line, so "it" could be heard as income tax having a $400 floor. That is false and is a common myth.
2. "The next due date is January fifteenth." changed to "Last payment for twenty twenty-six income: January fifteenth." The stat label is now "last estimated payment, 2026 income" with the sub "due Jan 15, 2027 (IRS)". The old line becomes wrong after Jan 15, and the Short stays up permanently. The new line stays accurate.
3. "set aside about a quarter of every side-hustle payment" changed to "set aside **a quarter or more** of every payment". The visual changed from "~25%" to "25%+". About 25% is the federal-only figure for the 12% bracket. The 22% bracket is about 30%, plus any state tax, so "about a quarter" understated for many viewers.
4. Description: added "after withholding and credits", "generally", the withholding alternative for people with a job, and "the right share depends on your bracket and state". I also updated two assert comments to match the new wording. The asserts themselves are unchanged.

Disclaimer ("Educational, not tax advice · US federal only · example") and description caveats are adequate. The script reads as education, not advice.

---

## Unresolved / for the producer
- 073: "M-L-M" pronunciation needs checking in voice_check after the render.
- 073: optional title tweak (see above).
- 074: must air before Jan 15, 2027, for the Jan 15 line to be useful. It stays accurate after that date.
- 069 is now at 105 words, the upper limit.
- No schedule slot exists yet for any of these five, so no air-date conflicts were checked.
