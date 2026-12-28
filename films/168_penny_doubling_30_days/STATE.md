# 168_penny_doubling_30_days: FINISHED (28 Dec 2026)

NEW topic (pillar money_math, currency USD). Airs Sat 16 Jan 2027 18:30 IST (Sat 16 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief168.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/168/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "A Penny Doubled for 30 Days: Only $5,243 on Day 20" (50 characters, the working title).

## Look: THE COURT AFTER HOURS
A school sports hall's honey-maple floor at night from above under warm high-bay lamps (glossy varnish, the lamps'
reflections), painted court lines (white sideline, red centre circle, royal-blue key). Words in varsity court paint
(white or gold with a navy keyline); copper pennies (day 10 = 512 of them, 32 x 16, to scale beside the single day-1
penny); in the blue key the TRUE-SCALE hero, 1,024 ivory dominoes (32 x 32, one domino = day 20's $5,242.88) that
fall as the days double: one row by day 25, half the floor by day 29, the whole gold lower half on day 30; navy enamel
readout plates; a blue Rule-of-72 panel; painted bars for $10,000 at 7% a year.

## Progress
- [x] research (28 Dec 2026): the day amounts are the brief's own calculation, re-done exactly (Decimal) and asserted
      in facts.py (day 20 $5,242.88, 25 $167,772.16 = 3.125%, 29 $2,684,354.56, 30 $5,368,709.12; last day 50%, last
      five 96.875%). Rule of 72 confirmed on SEC Investor.gov "What is compound interest?" (undated) + Nebraska DBF
      page (undated); 72/7 = 10.3, exact 10.2. 7% = example rate (labelled NOT A PROMISE). Nothing dropped.
- [x] facts.py, make_script.py -> script.json (122 words, 15 lines, 5 takes); beats lint 0 warnings
- [x] look THE COURT AFTER HOURS: school sports hall maple floor at night from above, warm high-bay lamps, glossy
      varnish, court paint (white sideline, red centre circle, royal-blue key), varsity type (white/gold, navy keyline),
      copper pennies, 1,024 ivory dominoes falling as the days double, navy enamel plates, blue Rule-of-72 panel, bars
- [x] fonts: Big Shoulders Display 800 (fig), Graduate (var), Barlow Condensed SemiBold/Bold/Medium (lab/labb/note)
- [x] make_board.py (maple, 28 domino faces, 3 pennies, shadows)
- [x] voice v1 (Chatterbox, 39.80 s): small.en all 1.00 except 4 (0.86 'a cent' heard 'Ascent') and 14 (0.92
      'Contounding'); medium.en beam 5 the same -> line 4 'one cent', line 14 'pays the most'; re-voicing T02 + T05
      (v1 takes + checks in scratch 168/takes_v1, voice_check*_v1.json)
- [x] voice v2: T02 + T05 re-voiced: small.en and medium.en beam 5 now 1.00 on all 15 lines (audio/voice_check.json
      merged, audio/voice_check_medium.json). 40.04 s timeline. VOICE FROZEN. words.json written.
- [x] scene.py: probes p1-p4 + strips (scratch 168/): A's figures peeked in at the top of the penny frame -> frame()
      anchor='top'; '1¢/DAY' labels and the penny heading cut at the frame edge in the pull-back -> land when wide;
      the L5 domino tiny in a big key -> close-up with its own label; HR1 cut while pulling back -> lands later, faster
      pull-back; the 3.1% plate sat inside the 26-30 box -> second row of that plate; bars narrowed (right margin);
      E->A whip held on the bars until 'and', then a fast whip
- [x] make_score.py, final_steps.sh, make_meta.py -> meta.json (thumb 1.6 / 1.0 for now), credits.md, LICENSES.txt
- [x] final #1 (1201 frames, render 261 s + captions 64 s; mix -15.0 LUFS, music stem -35.6 LUFS): 30 frames (scratch
      168/fin1_a.jpg, fin1_b.jpg), band crops (band1.jpg), close crops (crops1.jpg): clean on margins and band. Found:
      the DAY 25 / DAY 29 plates could land while the last dominoes of their wave were still falling -> each readout
      lands at max(word, wave end); days 26-29 waves start as line 7 ends; varsity keyline thinner; music +1.5 dB
- [x] thumbnails compared (scratch 168/thumbs.jpg, cut 1.0 vs 0.67): the re-centred one shows a dark seam at the top
      -> thumb_t 1.6, thumb_cut 1.0
- [x] final #2 (1201 frames, 40.03 s; render 249 s + captions 60 s; mix -15.0 LUFS, music stem -34.0 LUFS): 39 frames
      (scratch 168/fin2_a.jpg, fin2_b.jpg) + band crops + close crops: clean (readouts land after their waves, no
      text cut at the edges at rest, caption band empty, nothing ghosted beyond 0.3 s fades). Loop seam 2.6/255 mean,
      0.49 after a 6 px blur (grain only). Audit of every on-screen figure (scratch 168/tools/audit.py): all from
      facts.py, each landing on/after its word (frame-0 hook figures excepted, by design).
- [x] film_spec.py -> pipeline/specs/168_penny_doubling_30_days.json, output/168_penny_doubling_30_days.mp4 (=
      out/final_captions.mp4, 100 MB), output/168_penny_doubling_30_days_thumb.png (1.73 MB, 810x1440; thumb_t 1.6,
      thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/168_penny_doubling_30_days/final_steps.sh, then python3 make_meta.py 1.6 1.0 and
tools/film_spec.py. No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
Check: the two Rule-of-72 pages are undated (shown as CHECKED DEC 2026); 7% is an example rate labelled NOT A PROMISE;
every dollar figure is own calculation (asserted in facts.py).
