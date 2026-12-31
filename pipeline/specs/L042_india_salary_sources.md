# L042_india_salary - sources (researched 31 Dec 2026, UTC)

Fact base: `pipeline/specs/L042_india_salary_research.py`. READ = opened and read in full today; READ* = read through a page tool
(summaries/quotes); SECOND = seen only second-hand (search snippet, news summary, or a page that refused). COMPUTED figures are in the
`.py` file with asserts.

**Key date finding:** there is no PLFS annual report for July 2024 - June 2025. From January 2025 MoSPI moved the annual survey to the
calendar year. The latest annual earnings data is the PLFS Annual Report 2025 (January-December 2025), released 27 March 2026. The
file now on mospi.gov.in is a revised edition dated 29 May 2026, which changed the casual-labour wage figures.

## Primary and reputable sources (READ)

1. **MoSPI / NSO, Annual Report, PLFS 2025 (January-December 2025)**. Cover says March 2026; the revised PDF was created 29 May 2026 (653 pages).
   https://mospi.gov.in/uploads/publications_reports/publications_reports1780040415321_0624fb13-fb47-40bc-b470-7c7e9635c3ef_PLFS_2025_F_REV_29052026.pdf
   Taken from it:
   - Statement 7: shares of workers by status, 2022-2025, by sex and rural/urban. In 2025: self-employed 56.2%, regular wage/salaried 23.6%, casual 20.2%.
   - Statement 9: 73.1% of non-farm workers were in proprietary/partnership enterprises.
   - Statement 10: among non-farm salaried employees, 58.2% had no written contract, 47.3% had no paid leave and 51.7% had no social security (2025), with the 2022-2024 series.
   - Statement 11: regular salaried earnings, Rs 19,316 (2022), 20,408, 21,455 and 22,699 (2025), by sex and rural/urban.
   - Statement 12: casual labour, revised, Rs 453 a day (men 489, women 324).
   - Statement 13: self-employed, Rs 14,861 gross in the last 30 days.
   - Statement 14: hours worked.
   - Table 51: earnings by occupation, from Rs 12,270 to Rs 50,408.
   - MoSPI's comparability caution for 2025.
2. **PIB (MoSPI), "Periodic Labour Force Survey (PLFS) Annual Report, 2025"**, 27 Mar 2026, Release ID 2246009. I also viewed its chart images.
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=2246009
   Taken from it:
   - Release date and survey period.
   - The shift from the July-June cycle to the calendar year.
   - Salaried earnings: men Rs 22,891 → 24,217, women Rs 17,126 → 18,353.
   - Self-employed earnings: men 16,893 → 17,914, women 5,861 → 6,374.
   - 61.6 crore workers aged 15+ (41.6 crore men, 20.0 crore women).
   - Men reported 7.9 more hours a week in salaried jobs.
   - Casual-labour figures of the first edition (455 / 315). These are superseded by the revised report.
3. **MoSPI press note on the Annual Report PLFS 2025**, file dated 26 Mar 2026.
   https://www.mospi.gov.in/uploads/latestReleases/latest_release_1774607827733_3e8964a9-268b-4cc9-ad65-cfc8a9e32f08_Press_note_AR_PLFS_2025_23032025_V2.1_26032026_final.pdf
   Same text as the PIB release. It confirms the first-edition casual figures.
4. **MoSPI, Annual Report, PLFS 2023-24 (July 2023 - June 2024).**
   https://www.mospi.gov.in/sites/default/files/publication_reports/AnnualReport_PLFS2023-24L2.pdf
   Taken from it:
   - Shares of workers by status.
   - 53.4% of salaried employees not eligible for social security (the figure L037 used, now READ).
   - Quarterly earnings, for example Jul-Sep 2023: urban salaried Rs 23,361, rural Rs 16,261; casual Rs 497 urban, Rs 387 rural.
5. **MoSPI, Annual Report, PLFS 2017-18 (July 2017 - June 2018)**, 31 May 2019.
   https://www.mospi.gov.in/sites/default/files/publication_reports/Annual%20Report%2C%20PLFS%202017-18_31052019.pdf
   Taken from it:
   - Shares of workers by status.
   - 49.6% of salaried employees without social security.
   - Quarterly earnings for rural and urban only (there is no combined column), for example Jul-Sep 2017: urban salaried Rs 16,538, rural Rs 11,878; casual Rs 294 urban, Rs 232 rural.
6. **MoSPI, Quarterly Bulletin PLFS July-September 2026 (QB-31)**, 10 Nov 2026.
   https://www.mospi.gov.in/uploads/publications_reports/publications_reports1794297172776_05eae330-7f2d-45ec-84c5-07031201ecf1_PLFS_QB_July-Sept_2026_m.pdf
   It has no earnings data. Shares in current weekly status: self-employed 55.8%, salaried 25.8%, casual 18.4%. This is a different measure from the annual shares.
7. **PIB (MoSPI), "Changes in Periodic Labour Force Survey (PLFS) from 2025"**, 14 May 2025.
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=2128662
   Taken from it: the move to calendar-year reports and the larger sample.
8. **MoSPI CPI API**, All-India CPI, base 2012 = 100, Combined / Rural / Urban, monthly 2017-2025, all final. Read 31 Dec 2026.
   https://api.mospi.gov.in/api/cpi/getCPIIndex?base_year=2012&year=2025&state_code=99&sector_code=3&group_code=0&Format=JSON&limit=20
   Used to compute calendar-year averages (2022: 172.15, 2025: 195.08), all real-growth figures, and the October 2025 inflation of 0.25%.
9. **Bharti, Chancel, Piketty and Somanchi, "Income and Wealth Inequality in India, 1922-2023: The Rise of the Billionaire Raj"**, World Inequality Lab Working Paper 2024/09, March 2024.
   https://wid.world/www-site/uploads/2024/03/WorldInequalityLab_WP2024_09_Income-and-Wealth-Inequality-in-India-1922-2023_Final.pdf
   Table 2, 2022-23, pre-tax national income per adult:
   - Average Rs 2,34,551; median Rs 1,05,413.
   - Bottom 50% share 15.0%, top 10% share 57.7%, top 1% share 22.6%.
   - The quote "one would have to be at nearly the 90th percentile to earn the average income in India".
10. **World Inequality Lab, World Inequality Report 2026**, full PDF file dated 17 Sep 2026; India country sheet on p. 173.
    https://wir2026.wid.world/www-site/uploads/2026/09/World_Inequality_Report_2026.pdf
    The top 10% share is "equal to 58% in 2024"; the bottom 50% get 15%; India's transparency index is 4/20.
11. **PIB (Ministry of Finance)**, release on the income-tax time series and ITR statistics, 26 Oct 2023.
    https://www.pib.gov.in/PressReleasePage.aspx?PRID=1971680
    Taken from it:
    - 6.37 crore individual returns in AY 2021-22, of which 3.47 crore declared gross total income up to Rs 5 lakh.
    - The department's caveat that people below the taxable limit may not file.
    - Average gross total income about Rs 7 lakh.
    - The top 1% of individual filers had 14.6% of gross total income.
12. **PIB (MoF)**, 1 Jan 2024. https://www.pib.gov.in/PressReleasePage.aspx?PRID=1992182
    8.18 crore ITRs for AY 2023-24 filed by 31 Dec 2023.
13. **PIB (MoF)**, "Record 7.28 crore ITRs filed for AY 2024-25 till 31st July, 2024", 2 Aug 2024.
    https://www.pib.gov.in/PressReleasePage.aspx?PRID=2040669
    7,28,80,318 returns, about 72% of them under the new regime.
14. **PIB (MoF)**, Union Budget 2025-26 income-tax release, 1 Feb 2025.
    https://www.pib.gov.in/PressReleasePage.aspx?PRID=2098406
    No income tax up to Rs 12 lakh under the new regime; Rs 12.75 lakh for salaried taxpayers.
15. **PIB (Ministry of Labour & Employment)**, the four Labour Codes made effective from 21 Nov 2025, release of 21 Nov 2025, plus the PIB backgrounder of the same day.
    https://www.pib.gov.in/PressReleasePage.aspx?PRID=2192463 and https://www.pib.gov.in/PressReleasePage.aspx?PRID=2192524
    Taken from them: appointment letters, a statutory national floor wage, and the Code on Wages notified on 8 Aug 2019.
16. **PRS Legislative Research, "Code on Wages (Central) Rules, 2026"**, 30 Jun 2026.
    https://prsindia.org/files/bills_acts/bills_parliament/2026/Wages_Rules_2026.pdf
    Draft rules came out on 30 Dec 2025 and the final rules were notified on 8 May 2026. Rule 10 sets the method for the floor wage but no amount.
17. **PIB (MoLE), "ILO report on Indian Workers"**, 17 Mar 2021.
    https://www.pib.gov.in/PressReleasePage.aspx?PRID=1705410
    The National Floor Level Minimum Wage was Rs 176 a day (non-statutory). The median of state minimum wages was Rs 269 a day.
18. **IHD and ILO, India Employment Report 2024**, executive summary, March 2024.
    https://www.ilo.org/media/534736/download
    The quote: "real wages of regular workers either remained stagnant or declined" (2012-22). Also: about 82% of workers are in the informal sector and about 90% are informally employed.
19. **PTI wire copy (The Week), Rajya Sabha reply**, 6 Feb 2024. READ*.
    https://www.theweek.in/wire-updates/business/2024/02/06/del77-rsq-tax.amp.html
    Over 2.16 lakh people declared income above Rs 1 crore in AY 2023-24, counted to 31 Dec 2023.
20. **Wikimedia Commons** file and category pages, read through the page tool (READ*). The photo leads are in `PHOTOS` in the `.py` file.

## Seen only second-hand (SECOND) - not for screen without a label; most are left out

- **India Labour Observatory, "Average and median monthly salary in India, 2025 (PLFS)"**, by Abhinav Kumar and Ananya Pradhan.
  https://indialabourobservatory.com/data/plfs-2025/earnings/
  An unofficial computation from MoSPI unit-level data. For salaried employees: median Rs 15,000 (men 16,500, women 10,000), 10th percentile 7,000, 90th percentile 48,000. Its averages match MoSPI's exactly. MoSPI publishes no median.
- **Data For India**, Abhishek Waghmare, 30 Jan 2026 (updated 29 Oct 2026). https://www.dataforindia.com/salaried-jobs/
  Median earnings of casual workers about Rs 10,000 a month (2025). Unofficial; not used.
- **ILO/IHD full report, via Down To Earth.** Real salaried earnings (2012 prices) Rs 12,100 (2012) → 11,155 (2019) → 10,925 (2022). The full report was not opened.
- **CBDT "Income Tax Return Statistics for the AY 2023-24"** and the "Direct Taxes Data" page on incometaxindia.gov.in: refused (403).
  - Income-range counts for AY 2022-23 onward were not read. The blog figures that quote them disagree with each other.
  - Also unread: "76% of tax paid by people earning above Rs 50 lakh" (PTI sources) and "66% of filers with zero tax liability".
- **Income Tax Department via PTI**: 7.8 crore+ ITRs for AY 2026-27 by 31 Aug 2026 (Telangana Today, IBEF and Dev Discourse, 31 Aug - 1 Sep 2026).
- **SBI Research via Business Today**, 26 Oct 2024: crore-plus filers rose from about 44,000 (FY2013) to 2.2 lakh (FY2024). Not used.
- **National Floor Level Minimum Wage.** "w.e.f. 01.06.2017" comes from Parliament-reply snippets; the PDFs were not reachable. The claimed Rs 178 (2019) appears only in a weekly magazine and on an aggregator, so it is not used.
- **Floor-wage status.** HR and legal explainer pages from December 2026 say no floor-wage amount had been notified. This agrees with PRS, which says the rules set no amount.
- **Labour Ministry PIB snippet**: casual wages "Rs 294 (Jul-Sep 2017) → Rs 433 (Apr-Jun 2024)". This compares an urban-only figure with an all-India one, so it is not used.
- **Economic Survey 2024-25**: Rs 20,702 average salaried earnings (2023-24), seen only via a party website. Not used.
- **World Inequality Report 2026 launch date** (December 2025): from news reports only.

## Refused or unreachable today

- incometaxindia.gov.in (403)
- The first file of the PLFS 2025 report (403; the revised file was read instead)
- business-standard.com, deccanherald.com, taxscan.in (403)
- labour.gov.in PDF (404)
- eparlib.nic.in (proxy 502)
- rsdebate.nic.in (redirects to a script page on sansad.in)
- cpi.mospi.gov.in (connection reset; the MoSPI API was used instead)
- The HAL archive copy of the WIL paper (bot check; read on wid.world instead)

The WID data API was not used.
