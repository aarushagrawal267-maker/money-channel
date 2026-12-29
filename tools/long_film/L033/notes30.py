"""Writes fact_notes into films/L030_upi/script.json (text / spoken / gap / hero / typed untouched)."""
import json
import pathlib

P = pathlib.Path("/home/user/money-channel/films/L030_upi/script.json")
doc = json.loads(P.read_text())
N = [
    "NEW TOPIC, NO NEW RESEARCH: every fact, figure, date and quote comes from pipeline/specs/L030_upi_research.py and "
    "pipeline/specs/L030_upi_sources.md (researched 27 Dec 2026; READ = opened that day, SECOND = seen in a press report, "
    "snippet or third-party copy). Its constants, derived values and asserts are copied verbatim into facts.py (the MODEL "
    "BLOCK, lines 185-598); every spoken and on-screen figure is computed and asserted in facts.py's FILM BLOCK "
    "(python3 films/L030_upi/facts.py).",
    "HONESTY: SECOND figures are said 'as reported' / 'about' or shown REPORTED (Oct-Nov 2026 monthly data, app shares, 2016 "
    "months (approximate, no decimals), incentive payouts, fraud reply, Ministry of Finance 10-year figures). 9,500 a second "
    "is the November 2026 AVERAGE (no peak figure exists). 46% / 49% are ACI Worldwide's (2022, 2023), not the IMF's. "
    "₹20,000 crore is an industry estimate cited by NPCI. Fraud figures: Ministry of Finance written reply in the Lok Sabha, "
    "21 Dec 2026, as reported; said calmly with the proportion (about ₹4 per ₹1 lakh).",
    "TIME-SENSITIVE (screen only, facts.FEE_STATUS / CAP_STATUS / STATUS_AS_OF, re-checked by the coordinator before the final "
    "render and upload): the 0.4% shop fee (announced 15 Sep 2026, on hold since 13 Oct 2026: the voice says only 'announced "
    "... then, in October, it was put on hold'); the 30% cap (first announced Nov 2020; deadline 31 Dec 2022, extended to "
    "31 Dec 2024, then 31 Dec 2026 per sources.md [NPCI-CAP] Inc42 31 Dec 2024: hence 'pushed back more than once'; a further "
    "extension being weighed, Inc42 1 Dec / FPJ 10 Dec 2026).",
    "Line 1 [NPCI-M] SECOND: Nov 2026 24.72 bn transactions / 30 days = 824 mn a day = 9,537 a second (facts: round(per_sec_nov, -2) "
    "== 9,500); Business Today 1 Dec 2026 https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-"
    "every-second-and-a-record-824-million-a-day-570538-2026-12-01 ; Inc42 1 Dec 2026 https://inc42.com/buzz/upi-transactions-"
    "fall-2-9-mom-to-24-72-bn-in-november/",
    "Line 2 [RBI-PSI 24640] READ: UPI 24,068.38 mn of 27,534.32 mn digital payments in Sep 2026 = 87.4% ('nearly nine in ten', "
    "screen 87%); https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24640 (25 Nov 2026). Line 3 [PCI26] 'free for consumers "
    "since its launch in 2016' (Onmanorama 8 Aug 2026) and [NPCI-MDR] Q15/Q16 (consumers and P2P stay free).",
    "Lines 4-6 [RBI-ATM16] READ: PoS terminals March 2016 1,385,342 online + 326 offline = 13.9 lakh; [RBI-PSI 24640] READ: UPI QR "
    "codes (static) Sep 2026 8,855.05 lakh = 88.6 crore; ratio 639.05 ('more than six hundred'); https://rbi.org.in/Scripts/"
    "ATMView.aspx?atmid=61",
    "Lines 7-9: the promise and the open loop (no new fact; 'in ten years' = Aug 2016 to Dec 2026).",
    "Lines 10-12 [RBI-PSI 16714] READ (10 Jan 2017): debit cards 2015-16: 8,073.39 mn at ATMs vs 1,173.61 mn at PoS = 87.3% "
    "('nearly nine in ten debit card uses were cash withdrawals'); [RBI-CP16] READ (8 Mar 2016): card transactions per "
    "inhabitant India 6.7, China 14.4; https://rbi.org.in/scripts/PublicationReportDetails.aspx?ID=840",
    "Lines 13-15 [RBI-NEFT] SECOND: NEFT 24x7 only from 16 Dec 2019 (batches in banking hours before; the clock's batch times are "
    "an ILLUSTRATION); [RBI-PSI 16714] IMPS 2015-16 220.81 mn = 22 crore; at Nov 2026's 34.3 mn an hour = 6.43 h ('about six "
    "and a half hours').",
    "Line 16 [RBI-PP19] READ (21 Jan 2019): NPCI, a 'Not for Profit' company set up in December 2008 as an umbrella organisation "
    "for retail payment systems, with the guidance and support of the RBI and the Indian Banks' Association; https://rbi.org.in/"
    "scripts/PublicationReportDetails.aspx?ID=918 . Line 17: any app with any bank [IMF25]; the first months a trickle [EARLY].",
    "Lines 18-29 [PIB25] (virtual addresses, QR code payments, one app for many bank accounts, single-click 2FA), [IMF25] (free "
    "push and pull payments identified by a unique virtual ID; funds remain in users' bank accounts; interoperability; built "
    "over IMPS), [IMF23] (India Stack: identity, payments, data), [PIB26] (two-factor authentication; 2025: Aadhaar face "
    "authentication for UPI PIN onboarding), [LS-FRAUD] (device binding, PIN 2FA).",
    "Lines 30-32 [PIB26] pilot April 2016 with 21 member banks; [AIR-10Y] launch 11 Apr 2016; [NPCI16] live for customers of 21 banks "
    "on 25 Aug 2016; [EARLY]/[MoF26] SECOND 'a modest 90,000 transactions' in the debut month (approximate; News On AIR's '373' "
    "conflicts and is not used).",
    "Lines 33-34 [RIL16] READ: Jio services from 5 Sep 2016 (25 Aug -> 5 Sep = 11 days, asserted); [IMF23] READ: 'Entry of a new "
    "network operator in 2016 lowered the cost of mobile data by 90 percent'.",
    "Lines 35-38 [RBI-AR17] READ: 'withdrawal of legal tender character of nearly 86 per cent of value of notes in circulation on "
    "November 8, 2016'; [RBI-PSI 16714] PoS Nov 2016 15,89,263 = 15.9 lakh. No politics: no person named, no judgement.",
    "Lines 39-40 [IMF25] READ: 'The November 2016 demonetization shock sharply increased demand for non-cash payment forms' and users "
    "increasingly chose interoperable UPI; [IMFFD] 'pushed many users to try digital payments'.",
    "Lines 41-43 [EARLY] SECOND, approximate: Nov 2016 ~3 lakh, Dec 2016 ~20 lakh, Jan 2017 ~42 lakh ('as reported'); [PIB26] BHIM "
    "launched Dec 2016.",
    "Lines 45-47 [PIB25] READ: zero MDR on RuPay debit and BHIM-UPI since January 2020 (PSS Act s.10A, IT Act s.269SU); UPI P2M MDR "
    "had been up to 0.30% (NPCI), debit cards up to 0.90% (RBI); [CBDT] from 1 Jan 2020.",
    "Lines 49-54 [PIB26] 1 bn a month first Oct 2019 (38 months after Aug 2016: 'about three years in'), 5 bn Mar 2022; [RBI-PSI] "
    "10.59 bn Aug 2023 (first above 10 bn), 20.01 bn Aug 2025 (first above 20 bn; x1.89 in two years: 'nearly double'); [ACI23] "
    "46% (2022), [ACI24] 49% (2023): ACI Worldwide; [MAS23] PayNow-UPI linkage 21 Feb 2023.",
    "Lines 55-57 [NPCI-M] SECOND: Oct 2026 25.47 bn (record), Nov 2026 24.72 bn, ₹31.13 lakh crore, 824 mn a day.",
    "Lines 58-61 [MIB21]/[RBI-PSI 24427]: FY17 179 lakh -> FY26 24,16,168.86 lakh = x13,498 ('more than thirteen thousand times'); "
    "value x4,523; [NPCI16]/[PIB26] banks 21 -> 741 (Jul 2026); [AIR-USERS] 55.49 crore users onboarded (Jun 2026: 'signed up'); "
    "Jun 2026 22,716 mn / 55.49 crore = 40.9 a month each.",
    "Lines 62-66 avg FY17 ₹3,881 -> Nov 2026 ₹1,259 ('about ₹3,900' / '₹1,260'); [MoF26]/[AIR-10Y] 86% of P2M under ₹500 (FY26); "
    "[RBI-PSI 24427] FY26 value share 9.67% ('under a tenth'); [PIB26] live in 11 countries (24 Aug 2026).",
    "Lines 68-75 [NPCI-MDR] Q10 'Industry estimates indicate ... around ~₹20,000 crore annually' (/365 = ₹54.8 crore a day); "
    "[PIB25T] SECOND payouts ₹1,389 / ₹2,210 / ₹3,631 crore FY22-FY24 (x2.61: 'more than doubled in two years'; the figures on screen); [PIB25] FY25 scheme: 80% "
    "unconditional, 10% if technical declines < 0.75%, 10% if uptime > 99.5%; [BUD26] ₹2,000 crore for FY27 (= 10% of ₹20,000 "
    "crore); [PCI26] costs borne by banks and payment service providers.",
    "Lines 76-77 [NPCI-PPI] from 1 Apr 2023 interchange up to 1.1% on wallet (PPI) merchant payments above ₹2,000, 'no charge' to "
    "customers (Business Today 29 Mar 2023).",
    "Lines 78-81 [NPCI-MDR] READ (15 Sep 2026): 0.4% on P2M above ₹2,000, capped at ₹300 (from ₹75,000), small merchants (P2PM, up "
    "to ₹1 lakh a month) exempt, consumers and P2P free; deferred 13 Oct 2026 (DT Next); P2M up to ₹2,000 'more than 95%' (Q2).",
    "Lines 83-85 [OUT25] READ: disruptions 26 Mar, 2 Apr, 12 Apr 2025 (17 days: 'under three weeks'); NPCI: 'intermittent "
    "technical issues' (News On AIR, Greater Kashmir, 12 Apr 2025); no root cause published.",
    "Lines 86-90 [LS-FRAUD] SECOND: FY26 17.25 lakh cases, ₹1,300.43 crore; / ₹314 lakh crore paid = ₹4.14 per ₹1 lakh; safeguards "
    "listed in the reply (device binding, PIN 2FA, daily limits, NPCI's AI/ML monitoring).",
    "Lines 91-95 [NPCI-APP] SECOND: Nov 2026 PhonePe 45.30% + Google Pay 31.68% = 77.0%; [NPCI-CAP] 30% cap announced Nov 2020, "
    "deadlines pushed back (31 Dec 2022 -> 2024 -> 2026); [NPCI-M] Nov 2026 vs Nov 2025 volume +20.8% ('up about twenty-one percent').",
    "Lines 96-100: the lessons (the research file's STORY): free is never costless; small payments add up; instant cuts both ways "
    "(check the payee's name before the PIN; a PIN is never needed to receive money: UPI PINs authorise payments out, [IMF25] "
    "push / pull with the payer's approval).",
    "Lines 101-102: the finale, back to the hook (9,500 a second, Nov 2026 average).",
    "Pronunciation (Chatterbox, tested with Whisper small.en and medium.en before the build, scratchpad/L030/name_test*.log): "
    "acronyms spelled with hyphens in spoken (U-P-I, N-P-C-I, I-M-P-S, N-E-F-T, R-T-G-S, M-D-R, I-M-F, A-C-I, Q-R); 'ATMs' "
    "unhyphenated (hyphenated was heard 'ATNs'); BHIM -> 'Bheem'; PhonePe -> 'Phone-Pay'; RuPay -> 'Roo-pay'; 'U-P-I PIN' avoided "
    "(heard 'upipipi'); 'N-P-C-I watches' avoided (heard 'NPC iWatch'); lakh / crore / Aadhaar / kirana / demonetisation / Jio / "
    "PayNow / India Stack read acceptably.",
    "Chronology: story time only moves forward after the hook (make_beats: 0 warnings). Years that would step back were kept on "
    "screen only (Oct 2019 in line 49; the 2024-25 scheme in line 73; the outage dates, 2025, in line 83).",
]
doc["fact_notes"] = N
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False))
print(len(N), "fact notes")
