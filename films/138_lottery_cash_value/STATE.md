# 138_lottery_cash_value: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

NEW topic (pillar money_math, currency usd). Airs Wed 6 Jan 2027 06:30 IST (Tue 5 Jan, 8:00 pm ET).
Title (kept the working title, 56 chars): "Powerball Lump Sum vs Annuity: $2.04B Was Really $997.6M". No related long film.

## Research (26 Dec 2026, scratch 138/dl, curl HTTP 200)
- Confirmed from primary sources: powerball.com draw result Mon Nov 7, 2022 (estimated jackpot $2.04 billion, cash value
  $997.6 million, numbers 10 33 41 47 56 PB 10, jackpot winner CA); California Lottery release 14 Feb 2023 on powerball.com
  (sole winner, ticket sold in Los Angeles County, took the cash value $997.6 million); Powerball prize chart (30 graduated
  payments over 29 years; 1 in 292,201,338 per $2 play); Powerball FAQs (one immediate + 29 annual payments rising 5% a year;
  cash value = money required in the pool on draw day to fund the annuity; both before taxes); IRS IR-2025-103 (9 Oct 2025:
  2026 top rate 37%) and IR-2022-182 (2023 top rate also 37%); CBS LA 14 Feb 2023 (lump sum $997.6M, 1 in 292.2 million).
- Changed: the lead's "USA Today via Yahoo" page is The Hill (WGHP), 7 Nov 2022 (5% rule in 2022) - cited as such; the CBS
  page has no "30 payments / 29 years" (the prize chart and the CA Lottery release do).
- Still the record: AP/PBS list (16 Dec 2025) has $2.04B first; powerball.com showed the next jackpot at $113M on 26 Dec 2026.
- $630M = 997.6 x (1 - 0.37) = 628.5, said/shown "roughly", FEDERAL ONLY, arithmetic on screen; 48.9% = 997.6 / 2040.

## Look: THE DRAW STUDIO AFTER THE BROADCAST
A lottery-draw TV studio at night: a black-violet velour starcloth with twinkling fibre-optic points; every cluster a glossy
black acrylic set panel with a chrome trim inside a ring of chasing marquee bulbs; figures on amber / green LED dot-matrix
boards (drawn dot by dot, placeholders $???.? until spoken), six numbered balls dropping into a chrome tray, ANNUITY / CASH
push-button lamps, a clear acrylic ball drum. Type: Anton, Bungee, Asap Condensed. TRUE SCALE: the 30 graduated payments
(bars 1.05^k) stack into one $2.04B column; the cash column beside it is 48.9% as tall; the 37% tax slice lifts off,
leaving 30.8% (about $630M).

## Script (13 lines, 121 spoken words, one take per line) -- script.json (scratch 138/make_script.py)
1 $2.04 billion. The record Powerball jackpot. / 2 Its real cash value? $997.6 million. / 3 One California ticket won. The
winner took the cash. / 4 The headline was the annuity: 30 payments over 29 years, / 5 each one 5% bigger than the last. /
6 The cash value is what's in the prize pool on draw day. / 7 Invested for 29 years, it would pay all 30. / 8 Less than half
the headline. / 9 Then federal income tax, with a top rate of 37%. / 10 At that rate, roughly $630 million would be left. /
11 The odds of winning? 1 in 292 million. / 12 Lesson: turn big numbers into today's cash before you get excited. / 13 Even
when the headline says... (loops into 1)

## Progress
- [x] research, facts.py (asserts), script.json (+ fact_notes), beats lint 0 warnings
- [x] pronunciation test (scratch 138/vtest, medium.en beam 5): every phrase heard right
- [x] voice (Chatterbox, first build kept): 40.42 s (speech 35.37 + pauses 5.10). small.en 1.00 on 12 lines, line 1 0.89
      (number formatting only: '$2.04 billion'); medium.en beam 5 (audio/medium_check.py -> voice_check_medium.json): the
      same; split 0 flagged; words.json written. FROZEN. Whole mix (medium.en): word for word but numbers / 'each won'.
- [x] fonts/ + LICENSES.txt (Anton, Bungee, Asap Condensed; cond/hand via get_fonts)
- [x] make_board.py (drape, acrylic), scene.py (6 set panels: A B C | D F G), probes (5 rounds), strips (A->B, B->C, C->D,
      D->F, F->G, G->wide->A), edge check (scratch 138/tools/edgecheck.py) 0 issues at rest
- [x] make_score.py (E minor pad, synth bass, bells, drum rolls into the two reveals, hush after 'half', G major lesson,
      room tone), final_steps.sh (music -2.0 dB)
- [x] meta.json + credits.md (scratch 138/make_meta.py); description 2,944 bytes; translations es pt hi id de fr <= 60
- [x] finals #1-#2 reviewed (scratch 138/fin1a-b, fin2a-b, crops1): fixed 37% labels crossfading under ≈ $630M, line-1
      caption colon, bulb chase too dim, LED comma, music stem -28.7 -> -29.2 LUFS, placeholders for 37% / $630M earlier.
- [x] final #3 (1212 frames, 40.4 s, 1080x1920): 24 frames of out/final_captions.mp4 (fin3a-b.png) + full-res crops
      (crops3.png): type below 7 % at rest, caption band plain drape; near-empty scan: no run; loop seam mean 1.15/255,
      p99 4.0 (grain only). Mix -15.0 LUFS, -1.7 dBTP, ducked music -29.2 LUFS.
- [x] film_spec.py -> pipeline/specs/138_lottery_cash_value.json, output/138_lottery_cash_value.mp4 (87 MB),
      output/138_lottery_cash_value_thumb.png (1.56 MB, 810x1440; thumb_t 0.1, thumb_cut 0.655 = the hook panel re-centred)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/138_lottery_cash_value/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/138/
- Do NOT upload / schedule / commit.
