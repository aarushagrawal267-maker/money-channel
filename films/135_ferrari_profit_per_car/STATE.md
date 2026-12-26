# 135_ferrari_profit_per_car: FINISHED (26 Dec 2026)

STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, fonts/ not in git yet).

NEW topic (pillar business, currency field usd = non-INR; figures stay in EUR on screen). Airs Tue 5 Jan 2027 06:30 IST
(Mon 4 Jan, 8:00 pm ET). Working title "How Ferrari Makes Money: €117,000 Profit per Car".

## Research (26 Dec 2026)
- Primary source: Ferrari N.V. FY 2025 results press release (10 Feb 2026). WebFetch 403; downloaded with curl (HTTP
  200, 12 pages) -> scratch 135/dl/fy25.pdf, fy25.txt (pdftotext -layout).
- Leads: all confirmed: shipments 13,640 (2024: 13,752, -112); net revenues EUR 7,146m (+7%, 2024 6,677); net profit
  EUR 1,600m (+5%, 2024 1,526; 4.85%); EBIT margin 29.5% (confirmed, not used); 1,600m / 13,640 = EUR 117,302.
- Added from the same release: CEO "carefully-managed volume strategy", "our order book extends towards the end of
  2027"; deliveries "deliberately designed to be substantially flat"; cars and spare parts EUR 6,005m (+5%, "richer
  product and country mix, as well as personalizations"); sponsorship, commercial and brand EUR 820m (+22%); other 321.
- Photos: assets/photos has no Ferrari (only a Lamborghini, wrong company); Openverse hung once and then answered 429:
  built without a photo.

## Look: THE ROSSO ATELIER AT NIGHT
A supercar maker's finishing atelier after hours: carbon-fibre twill wall panels between brushed-aluminium rails, LED
light bars, red lacquer, engraved aluminium plaques. Hook: a red supercar silhouette (generic, no badge) on a black
plinth under a light bar, €117,000 in gold Bodoni above. Production board of 13,752 tiny car icons (1 ICON = 1 CAR;
112 go hollow), two rev-counter dials (revenue +7%, net profit +5%), a board of 117 red paint chips (1 CHIP = €1,000),
a lacquered revenue bar (sponsorship/F1/brand €820m), a velvet rope, an order-book wall planner (Feb 2026 -> late
2027), a fan deck of paint chips and leather swatches, the lesson plaque.

## Script (13 lines, 122 spoken words, one take per line) -- script.json (scratch 135/make_script.py)
1 €117,000 of profit per car. / 2 That's Ferrari in 2025, a year it sold fewer cars. How? / 3 It shipped 13,640 cars,
/ 4 112 fewer than the year before. / 5 Yet revenue rose 7%, to €7.1 billion. / 6 Net profit rose about 5%, to €1.6
billion. / 7 Divide it by cars shipped: about €117,000 each. / 8 That also counts sponsorship, Formula 1 and brand
income. / 9 The trick: Ferrari builds fewer cars than buyers want, on purpose. / 10 Its order book runs toward the end
of 2027. / 11 So buyers wait, and pay for pricier models and personalization. / 12 The lesson: scarcity is a pricing
strategy. / 13 Selling less is how Ferrari makes... (loops into 1)

## Progress
- [x] research, facts.py (asserts), script.json (+ fact_notes), beats lint 0 warnings
- [x] pronunciation test (scratch 135/vtest, medium.en beam 5): all 10 test phrases heard right ("Formula 1", "2027",
      "13,640", "117,000"); only "in a year" heard "and a year" -> line 2 reworded
- [x] voice (Chatterbox, 26 Dec, first build, kept): 43.20 s (speech 38.28 s + pauses 4.95 s). small.en
      (audio/voice_check.json): 1.00 on 12 lines; line 7 0.77: "Divide it" was heard "divided" in both checks, so the
      line's text/spoken were changed to "Divided by cars shipped: ..." to match the take (no re-voice; then 1.00).
      medium.en beam 5 (audio/medium_check.py -> audio/voice_check_medium.json): 1.00 on all 13 lines. split_takes:
      0 flagged. Voice FROZEN (KEEP_TAKES=1 rebuild after the text change). word_times.py -> audio/words.json
- [x] fonts/ + LICENSES.txt (DM Serif Display figures: Bodoni Moda's euro sign read as "C" and its hairline minus /
      hyphen vanished), make_board.py (carbon, alu, leather, cars.png = 13,752 cells, the 112 GAP block 8x14 bottom
      right), scene.py
- [x] probes (4 rounds, one per line + every 1 s) + strips of the big moves (A->B dive, B->C, D->E, G->H, wide->A);
      edge check (scratch 135/tools/edgecheck.py) 0 issues at rest; glyph check none missing.
      Fixed: hook figure font, 13,640 cut at the left, the 112 invisible (now a block + ring), dial readouts collided
      with numerals, line-11 framing cut the planner / ON PURPOSE (now the whole bay), FEWER CARS label stayed into the
      loop, close-up at zoom 2.6 still a mesh (now zoom 6 with vector icons), empty top of F, empty lower half of H.
- [x] make_score.py (pad, engine-pulse bass, piano-like notes; engine idle under the hook, revs on the dials),
      final_steps.sh
- [x] meta.json, credits.md (scratch 135/make_meta.py), photos.json (no photos, no recreations)
- [x] final #1 (1291 frames, 43.03 s): 22 frames of out/final_captions.mp4 (scratch 135/fin1a-b.png) + full-res crops
      (crops1.png). Fixed after it: the NET PROFIT needle crossed the dial's title at +5% (titles now above the dials,
      '% VS 2024' dropped), no year label in the division cluster (arithmetic line now ends '· FY2025'), the car's
      intake (gradient), a sheen across the car board when 13,640 lands.
- [x] final #2 (render 394 s + captions; 1291 frames, 43.03 s, 1080x1920): 22 frames of out/final_captions.mp4 (scratch
      135/fin2a-b.png) + full-res crops (crops2.png): all type below 7 % at rest, caption band plain carbon; edge check
      0 issues; glyph check none missing; near-empty scan: no run (lowest samples mid-whip); loop seam mean 1.19/255,
      p99 4.0 (grain only). Mix -15.0 LUFS (ducked music -28 LUFS); whole mix medium.en word for word (only number
      formatting).
- [x] film_spec.py -> pipeline/specs/135_ferrari_profit_per_car.json, output/135_ferrari_profit_per_car.mp4 (114 MB),
      output/135_ferrari_profit_per_car_thumb.png (1.46 MB, 810x1440; thumb_t 0.1, thumb_cut 1.0 = the hook frame as
      is: HOW DOES FERRARI MAKE / €117,000 / PER CAR? over the red car). Description 1,984 bytes.
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/135_ferrari_profit_per_car/final_steps.sh, then tools/film_spec.py. No shared tool changed.
Note: scene.py LOOP = (round(dur*30) - 3) / 30 is unused by any periodic motion here (the delivered file has 1291
frames); the last 0.6 s hold the frame-0 camera key frame by frame.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/135/
- Do NOT upload / schedule / commit.
