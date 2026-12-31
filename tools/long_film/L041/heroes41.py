"""L041_home_loan: hero / typed of every line (1-26 = what chapter I builds; 27-94 = stage 1's PLAN, marked "PLAN": later
stages refine their own lines with heroes41_sN.py) and the fact_notes. Asserts text / spoken / gap_after / id unchanged
against script_voiced.json (once it exists). Then run make_beats.py (0 warnings)."""
import json
import pathlib
import sys

P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L041_home_loan/script.json")
VOICED = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L041/script_voiced.json")
doc = json.loads(P.read_text())
if VOICED.exists():
    v = json.loads(VOICED.read_text())
    a = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in doc["takes"] for l in t["lines"]]
    b = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in v["takes"] for l in t["lines"]]
    assert a == b, "the voice fields changed: the voice is FROZEN"

H = {
 1: ("1A frame 0: the question WHY DOES ₹50 LAKH / COST ₹1.04 CRORE? and two bars inlaid in the terrazzo on ONE scale: "
     "BORROWED ₹50 LAKH (white chips) lit", "WHY DOES ₹50 LAKH · COST ₹1.04 CRORE? · BORROWED · ₹50 LAKH"),
 2: ("1A: the REPAID bar (₹1.04 CRORE) lit, 2.08× bracket", "REPAID · ₹1.04 CRORE · 2.08×"),
 3: ("1A: the ILLUSTRATION plate lights (its assumptions); the 8.5% note with SBI's dated card range",
     "ILLUSTRATION · ₹50 LAKH · 20 YEARS · 8.5% FLOATING · RATE UNCHANGED UNLESS STATED · PRINCIPAL AND INTEREST ONLY"),
 4: ("1A: the repaid bar's 240 treads (20 flights) show; ONE big tread beside it with the unit 1 TREAD = 1 EMI = ₹43,391",
     "1 TREAD = 1 EMI = ₹43,391 · 12 TREADS = 1 YEAR · 240 × ₹43,391"),
 5: ("1A: the top of the repaid bar turns red-oxide: the interest block, bracketed (₹54.1 LAKH)", "INTEREST · ₹54.1 LAKH"),
 6: ("1A: a dashed brass line from the borrowed bar's top: the interest block is taller than the loan",
     "₹54.1 LAKH > ₹50 LAKH"),
 7: ("1B: ten flights of treads walked (the first 120 EMIs); the PAID column fills to ₹52.1 LAKH (on the same scale)",
     "AFTER 10 YEARS · 120 EMIs · PAID SO FAR · ₹52.1 LAKH"),
 8: ("1B: the LOAN column drains only from ₹50 to ₹35.0 LAKH: STILL OWED", "STILL OWED · ₹35.0 LAKH"),
 9: ("1B right: three tied files (open questions); file A's chit lights", "A · 10 YEARS PAID, UNDER A THIRD CLEARED?"),
 10: ("1B: file B lights", "B · THE STRETCH · 20 YEARS INTO 50?"),
 11: ("1B: file C lights", "C · ONE CHOICE · OVER 3× THE COST?"),
 12: ("1C: ONE big tread = ONE EMI (₹43,391), blank grey terrazzo", "ONE EMI = ₹43,391"),
 13: ("1C: the balance column STILL OWED lights left of the tread; INTEREST FIRST", "STILL OWED · INTEREST FIRST"),
 14: ("1C: the rule plate: INTEREST = BALANCE × 8.5% ÷ 12 and a ring of 12 month segments, one lit (0.708% a month)",
      "INTEREST = BALANCE × 8.5% ÷ 12 · 8.5% ÷ 12 = 0.708% A MONTH"),
 15: ("1C: the tread fills: red-oxide interest from the left (true share), white for the rest", "THE REST REPAYS THE LOAN"),
 16: ("1D: EMI 1's tread; the balance plate ₹50,00,000 lands", "EMI 1 · ₹50,00,000"),
 17: ("1D: the red-oxide part fills: ₹35,417 lands", "INTEREST · ₹35,417"),
 18: ("1D: the white part: ₹7,974; 82% INTEREST ringed", "OFF THE LOAN · ₹7,974 · 82% INTEREST"),
 19: ("1D: EMI 2's tread below: ₹49,92,026 owed, ₹35,360 interest, ₹8,031 off the loan (a little less / more)",
      "EMI 2 · ₹49,92,026 · ₹35,360 · ₹8,031"),
 20: ("1E: the first flight of 12 treads (year 1), each two-tone; ₹4.21 LAKH interest vs ₹99,511 off the loan",
      "YEAR 1 · 12 EMIs · ₹4.21 LAKH · ₹99,511"),
 21: ("1E: a brass 80% line across the flight: every red part passes it", "80% LINE · ALL 12 ABOVE 80% INTEREST"),
 22: ("1F: THE STAIR: 20 flights × 12 treads laid flight by flight; the red-oxide part shrinks year by year",
      "THE WHOLE LOAN · 240 TREADS · Y1 ... Y20"),
 23: ("1F: tread 143 (flight 12) ringed in the accent: EMI 143 · YEAR 12", "EMI 143 · YEAR 12 · PRINCIPAL > INTEREST AT LAST"),
 24: ("1F: tread 166 (flight 14) marked", "EMI 166 · YEAR 14 · HALF THE LOAN REPAID"),
 25: ("1F: flights 1-10 bracketed: ₹15.0 LAKH of ₹50 LAKH repaid; a NEW tied file A opens (answer A)",
      "10 YEARS · ₹15.0 LAKH OF ₹50 LAKH · 30% OF THE LOAN · UNDER A THIRD · A · ANSWERED"),
 26: ("1F: ten dashed flights extend the stair (30 YEARS?); NEXT: II · THE TENURE TRADE; the accent arrow out RIGHT",
      "30 YEARS? · NEXT: II · THE TENURE TRADE"),
}
PLAN = {   # stage 1's plan for II-VI (refine freely; keep the facts and the callbacks)
 27: "PLAN 2A: three stairs side by side, 20 / 25 / 30 flights (one tread = one EMI)",
 28: "PLAN 2A: the three EMIs land as tread widths / short bars on one ₹ scale",
 29: "PLAN 2B: the three interest blocks rise as tall bars on the same scale",
 30: "PLAN 2B: ₹4,945 a month less vs ₹34.3 lakh more interest",
 31: "PLAN 2C: the rate grid: 8% / 8.5% / 9% at 20 years (EMI)",
 32: "PLAN 2C: 9% lands",
 33: "PLAN 2C: even at 8%: just over ₹1 crore (COMPUTED)",
 34: "PLAN 2D: the LTV block: a home's value as a floor area of tiles",
 35: "PLAN 2D: the band ABOVE ₹30 LAKH UP TO ₹75 LAKH: 80% (RBI · CREDIT FACILITIES DIRECTIONS)",
 36: "PLAN 2E: home ≥ ₹62.5 LAKH = ₹50 LAKH loan + ₹12.5 LAKH own",
 37: "PLAN 2E: own money ₹12.5 LAKH + stamp duty and registration on top (not counted by the bank)",
 38: "PLAN 2F: a floating tread wobbles; NEXT: III; arrow out LEFT",
 39: "PLAN 3A: the RBI building photo (CC BY 4.0) or a drawn repo dial",
 40: "PLAN 3A: EXTERNAL BENCHMARK · 1 OCT 2019 · NEW FLOATING-RATE RETAIL LOANS · BANKS",
 41: "PLAN 3B: the allowed benchmarks (repo; 3- and 6-month T-bill yields; other FBIL)",
 42: "PLAN 3B: repo + spread = your rate",
 43: "PLAN 3B: RECREATION card: 'reset at least once in three months' (RBI, 4 Sep 2019)",
 44: "PLAN 3C: the repo step line from 0: 4.00 to 6.50 (May 2022 - Feb 2023)",
 45: "PLAN 3C: +2.5 POINTS IN 9 MONTHS",
 46: "PLAN 3C: SBI's EBLR line 2.65 above, also +2.5 (SBI · EBLR HISTORY)",
 47: "PLAN 3D: one step on the example",
 48: "PLAN 3D: +25 BP: +₹794 A MONTH OR +12.4 MONTHS (ILLUSTRATION)",
 49: "PLAN 3D: +50 BP: +₹1,595 OR +27.2 MONTHS",
 50: "PLAN 3D: −50 BP: −₹1,569 OR −20 MONTHS",
 51: "PLAN 3E: two levers: EMI vs tenure; who decides?; NEXT: IV",
 52: "PLAN 4A: the 2022-23 ILLUSTRATION: 6.75%, EMI ₹38,018 (ASSUME_SHOCK on screen)",
 53: "PLAN 4A: +2.5 to 9.25%",
 54: "PLAN 4A: EMI 13: ₹37,598 interest of ₹38,018",
 55: "PLAN 4B: the stair keeps going down: 599 treads, about 50 years",
 56: "PLAN 4B: ₹1.78 CRORE vs ₹41.2 LAKH",
 57: "PLAN 4B: 9.35%: the EMI no longer covers the interest (never ends)",
 58: "PLAN 4B: ILLUSTRATION · ARITHMETIC ONLY · LENDERS CAP TENURE BY POLICY",
 59: "PLAN 4C: RECREATION card: the RBI, 10 Aug 2023",
 60: "PLAN 4C: the card's last words marked; answer B (a NEW tied file B opened)",
 61: "PLAN 4D: the 2023 rules: told at sanction and at every increase (18 AUG 2023 · ALL LOANS BY 31 DEC 2023)",
 62: "PLAN 4D: choices: higher EMI · longer tenure · a mix · prepay any time",
 63: "PLAN 4D: no negative amortisation · quarterly statement with EMIs left",
 64: "PLAN 4D: fixed-rate switch: lender's option since 1 OCT 2025",
 65: "PLAN 4E: NEXT: V; arrow out LEFT",
 66: "PLAN 5A: no pre-payment charge (5 JUN 2012 · BANKS · FLOATING-RATE HOME LOANS)",
 67: "PLAN 5A: 7 MAY 2014: ALL FLOATING-RATE TERM LOANS TO INDIVIDUALS (NON-BUSINESS, 2 AUG 2019)",
 68: "PLAN 5B: DIRECTIONS 2 JUL 2025 · LOANS FROM 1 JAN 2026: BANKS, CO-OP BANKS, NBFCs INCL. HFCs",
 69: "PLAN 5B: any source, no lock-in; fixed-rate: the lender's policy",
 70: "PLAN 5C: ₹5 lakh after EMI 60 (₹44.06 lakh owed): a run of treads lifted out",
 71: "PLAN 5C: keep the EMI: 204 treads, 36 fewer",
 72: "PLAN 5C: ₹10.7 LAKH less interest",
 73: "PLAN 5D: keep the end date: EMI −₹4,924, ₹3.9 LAKH saved; two balance curves",
 74: "PLAN 5D: a trade-off: emergency fund, costlier debt (not advice)",
 75: "PLAN 5E: NEXT: VI; arrow out RIGHT",
 76: "PLAN 6A: the repo path 2025: four cuts, −1.25 (step line from 0)",
 77: "PLAN 6A: two rises in 2026: 6.00% (AS OF DEC 2026 · RBI · 4 DEC 2026); SBI EBLR 8.65% (SBI · 15 DEC 2026)",
 78: "PLAN 6B: +0.75 from EMI 13 on the example",
 79: "PLAN 6B: keep the EMI: +39 treads, +₹16.6 LAKH",
 80: "PLAN 6B: raise the EMI ₹2,321: +₹5.3 LAKH",
 81: "PLAN 6B: ×3 (more than); answer C (a NEW tied file C opened)",
 82: "PLAN 6C: tax plate (SRC_TAX)",
 83: "PLAN 6C: section 22 (formerly 24(b)): ₹2 LAKH cap (₹30,000 if conditions not met)",
 84: "PLAN 6C: year-1 interest ₹4.21 LAKH vs the cap: 2.1×",
 85: "PLAN 6C: section 123 + Schedule XV (formerly 80C): ₹1.5 LAKH shared",
 86: "PLAN 6C: section 202 default regime: neither",
 87: "PLAN 6D: 100-cell square: about 15 = housing, ₹34.92 LAKH CRORE (30 SEP 2026 · RBI BULLETIN)",
 88: "PLAN 6E: habits (not advice): the KFS's total interest line (RECREATION form)",
 89: "PLAN 6E: benchmark · spread · reset dates",
 90: "PLAN 6E: ask in writing: EMI or tenure?",
 91: "PLAN 6E: quarterly statement: EMIs left",
 92: "PLAN 6E: how will a prepayment be applied?",
 93: "PLAN finale: back to 1A's two bars",
 94: "PLAN finale: the three levers between them: rate, tenure, paying early (end screen)",
}
for t in doc["takes"]:
    for l in t["lines"]:
        i = l["id"]
        if i in H:
            l["hero"], l["typed"] = H[i]
        else:
            l["hero"], l["typed"] = PLAN[i], ""
doc["fact_notes"] = [
 "NO NEW RESEARCH: every fact, figure, date and quote is from pipeline/specs/L041_home_loan_research.py and "
 "L041_home_loan_sources.md (built 31 Dec 2026); facts.py holds the research file's MODEL BLOCK verbatim and asserts every "
 "on-screen and spoken figure (FILM BLOCK). SECOND-hand items are left out.",
 "THE EXAMPLE (ILLUSTRATION, COMPUTED): Rs 50 lakh, 20 years, 8.5% floating (a round rate inside SBI's Home Loan (TL) card "
 "range 8.00%-9.30%, SBI, 15 Dec 2026), rate unchanged unless stated, principal and interest only. EMI = P r (1+r)^n / ((1+r)^n "
 "- 1), r = 8.5%/12 = 0.708%, n = 240 -> Rs 43,391.16; 240 x 43,391.16 = Rs 1.0414 crore; interest Rs 54.14 lakh (2.08x). EMI 1: "
 "50,00,000 x 0.085/12 = Rs 35,417 interest, Rs 7,974 principal (81.6%); EMI 2: 49,92,026 x 0.085/12 = Rs 35,360, Rs 8,031. Year 1: "
 "Rs 4,21,182 interest, Rs 99,511 principal; each of EMIs 1-12 is over 80% interest. Crossover EMI 143 (year 12); half the loan "
 "repaid at EMI 166 (year 14). After 10 years: paid Rs 52.07 lakh, owed Rs 34.96 lakh (Rs 15.04 lakh repaid = 30.1%, under a third).",
 "Interest at monthly rests: RBI (Commercial Banks - Interest Rates on Advances) Directions, 2025, 28 Nov 2025, para 6(7) "
 "[RBI-IRA-2025].",
 "II (PLAN): GRID at 8.5%: EMI 43,391 / 40,261 / 38,446; interest 54.1 / 70.8 / 88.4 lakh; 30 vs 20 years: Rs 4,945 a month less, "
 "Rs 34.3 lakh more interest; at 8% / 9% (20 years): 41,822 / 44,986; at 8% the total is just over Rs 1 crore. LTV: RBI Credit "
 "Facilities Directions (updated 1 Oct 2026) para 111: above Rs 30 lakh to Rs 75 lakh, at most 80%; para 113: stamp duty and "
 "registration not counted -> a Rs 50 lakh loan needs a home of at least Rs 62.5 lakh, Rs 12.5 lakh own money (COMPUTED).",
 "III (PLAN): EBLR rule RBI/2019-20/53 (4 Sep 2019; new floating-rate retail loans of banks from 1 Oct 2019; benchmarks incl. "
 "the repo; 'reset at least once in three months'); repo 4.00% before 4 May 2022 (COMPUTED from 'by 40 basis points to 4.40') "
 "to 6.50% on 8 Feb 2023 (+2.50 in 9 months); SBI EBLR 6.65 -> 9.15 (+2.50) [SBI-EBLR-HIST]. Steps from EMI 1 (STEPS): +25 bp "
 "+Rs 794 or +12.4 months; +50 bp +Rs 1,595 or +27.2 months; -50 bp -Rs 1,569 or -20.0 months. ('Within days' is NOT said for "
 "2022: SBI moved 28 days after 4 May 2022; the 6-11 day lag is computed only for 2023-2026.)",
 "IV (PLAN): 2022-23 ILLUSTRATION (arithmetic only; lenders cap tenure by policy): 6.75% -> EMI Rs 38,018; +2.50 after 12 EMIs "
 "(9.25%): EMI 13 interest Rs 37,598; EMI kept -> 599 EMIs (49 y 11 m), interest Rs 1.78 crore vs Rs 41.2 lakh; breakeven 9.35%. "
 "The RBI, 10 Aug 2023 (Statement on Developmental and Regulatory Policies): 'several instances of unreasonable elongation of "
 "tenor of floating rate loans by lenders without proper consent and communication to the borrowers.' Reset rules RBI/2023-24/55 "
 "(18 Aug 2023; all loans by 31 Dec 2023); fixed-rate switch at the lender's option from 1 Oct 2025 [RBI-IRA-AMEND-2025].",
 "V (PLAN): pre-payment: 5 Jun 2012 (banks, floating-rate home loans), 7 May 2014 (all floating-rate term loans to individuals), "
 "2 Aug 2019 (non-business), Directions 2 Jul 2025 for loans sanctioned / renewed from 1 Jan 2026 (banks, co-op banks, NBFCs incl. "
 "HFCs; any source; no lock-in; fixed-rate: the lender's policy). Rs 5 lakh after EMI 60 (owed Rs 44.06 lakh): keep EMI -> 204 "
 "EMIs (36 fewer), Rs 10.7 lakh less interest; keep the end date -> EMI -Rs 4,924, Rs 3.9 lakh saved. Dates on screen only (the "
 "voice says no year in V: VI starts in 2025).",
 "VI (PLAN): repo 2025: 6.50 -> 6.25 (7 Feb) -> 6.00 (9 Apr) -> 5.50 (6 Jun) -> 5.25 (5 Dec) = four cuts, -1.25; 2026: 5.50 (7 Oct), "
 "6.00 (4 Dec) [RBI-MPC]; as of December 2026. +0.75 from EMI 13 (RISE): keep the EMI -> 39 more EMIs, +Rs 16.6 lakh; raise it "
 "Rs 2,321 -> +Rs 5.3 lakh (over 3x). Tax: Income-tax Act, 2025, in force 1 Apr 2026: s.22 (formerly 24(b)) Rs 2,00,000 cap "
 "(self-occupied; Rs 30,000 otherwise); s.123 + Schedule XV (formerly 80C) Rs 1,50,000 shared; s.202 default regime allows neither "
 "for a self-occupied home. Year-1 interest Rs 4.21 lakh = 2.1x the cap. Bank housing loans Rs 34,91,702 crore on 30 Sep 2026 "
 "(RBI Bulletin T15, 25 Nov 2026), ~15.2% of bank credit (different returns: 'about 15%'). KFS with total interest since 1 Oct 2024.",
 "DATE RULE / TIME_SENSITIVE: the voice never says today / now / currently / this year about a rate or a tax rule (the RBI "
 "decides on Fri 5 Feb 2027, 3 days before airing; the Budget may propose tax changes). Screen: SRC_REPO, SRC_SBI, SRC_CREDIT, "
 "SRC_TAX.",
 "CARE: no advice (habits, not orders); no lender recommended (SBI = dated published data only); ILLUSTRATION / COMPUTED labels; "
 "quotes exact and dated, RBI officials not named; no politics; no fear-mongering (rates also fell in 2025).",
 "Chronology lint: after take 1 the years in `text` only move forward (2019, 2022, 2023, 2025, 2026); back-references in V are "
 "said without a year (dates on screen only).",
 "Pronunciation test (name_test41.py, small.en + medium.en, beam 5): 'E M I', 'R B I', 'S B I', 'E B L R', lakh, crore, repo, "
 "basis points, amortisation heard right (see STATE.md 'The voice').",
]
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed / fact_notes written:", P)
