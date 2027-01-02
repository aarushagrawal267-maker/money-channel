# Credits: 190_social_security_tax_cap_192300 ("Social Security Tax Limit 2027: It Stops at $192,300")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the black steel bench, the kraft
  pattern sheets and masking tape, every glass tube (the words, the figures, the four rows of the year), the ribbon
  burner, the spare glass, the wires and the unbranded transformer, and the EXAMPLE pay stub (not a real stub; its
  amounts are computed in facts.py for the example salary).
- No logo, agency seal or brand mark is drawn. SSA and IRS are named only as sources, in type.
- Drawn to scale: the EXAMPLE year ($1,000,000 in 52 equal weekly paychecks of $19,230.77) is four rows of 13 weeks, one
  week = one length. The red Social Security tube is lit for the first 9.9996 weeks ($192,300 = 19.23% of the year)
  and dark for the other 42; the violet 0.9% tube starts at week 10.4 ($200,000).

## Figures and sources

- Social Security Administration, '2027 Cost-of-Living Adjustment (COLA) Fact Sheet', October 14, 2026: https://www.ssa.gov/cola/factsheets/2027.html (table "Maximum Taxable Earnings": $184,500 in 2026, $192,300 in 2027;
  Medicare "No Limit"; OASDI 6.2%, HI 1.45%).
- SSA Office of the Chief Actuary, 'Contribution and Benefit Base', 2027 determination, October 2026: https://www.ssa.gov/oact/cola/cbb.html ("an individual with wages equal to or larger than $192,300 would
  contribute $11,922.60 to the OASDI program in 2027, and his or her employer would contribute the same amount").
  ssa.gov answers 403 to this machine, so both SSA pages were read through ssa.gov-restricted web search (2 Jan 2027).
- IRS, 'Topic no. 751, Social Security and Medicare withholding rates', reviewed December 17, 2026: https://www.irs.gov/taxtopics/tc751 ("For earnings in 2027, this base limit is $192,300").
- IRS, 'Questions and answers for the Additional Medicare Tax', reviewed October 25, 2026: https://www.irs.gov/businesses/small-businesses-self-employed/questions-and-answers-for-the-additional-medicare-tax (employers withhold the 0.9% on wages above $200,000 in a
  calendar year; no employer match). IRS Topics 554, 560 and 608 for self-employment, the filing-status thresholds and
  excess withholding with two employers.
- Cross-check: Journal of Accountancy (Martha Waggoner), 'Social Security wage base and COLA announced for 2027', October 14, 2026: https://www.journalofaccountancy.com/news/2026/oct/social-security-wage-base-and-cola-announced-for-2027/
- Leads: $192,300 (2027) and $184,500 (2026), $11,922.60, 1.45% with no limit: confirmed. "About 10 weeks" for $1 million:
  computed and asserted, labelled EXAMPLE (equal weekly paychecks, wages only, one employer). "Take-home pay rises"
  was not said: the film says no Social Security tax is withheld for the other 42 weeks, that Medicare
  keeps going and that employers withhold an extra 0.9% above $200,000. The 2026 figure is in the description only.

## Fonts

See fonts/LICENSES.txt: Tilt Neon (OFL), Barlow Condensed (OFL),
Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a slow night-drive groove in A minor: a warm detuned pad, a plucked pulse bass, a soft
kick and rim, a sparse FM electric piano; the bass drops out while the red glass is dark and the harmony lifts to C
major for the lesson), plus a relay click and high-voltage crackle for every tube that strikes, a rising buzz for
every run of light, a tape tear for every label and the bench's transformer hum and gas hiss; whooshes by the skill's
build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (with a check
of every spoken figure).
