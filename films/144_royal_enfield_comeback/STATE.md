# 144_royal_enfield_comeback: FINISHED (26 Dec 2026)

NEW topic (pillar case_study, currency INR; figures are motorcycles). Airs Fri 8 Jan 2027 06:30 IST (Thu 7 Jan, 8:00 pm ET).
STATUS: FINISHED. Working title kept: "Royal Enfield Almost Shut Down. Now It Sells 10 Lakh Bikes" (58 chars).
Not uploaded, not scheduled, not committed.

## Research (26 Dec 2026; pages in scratch 144/dl)
- Business Today 16 Apr 2018 CONFIRMED: barely 2,000 bikes a month, a third of installed capacity; prone to breakdowns;
  huge accumulated losses; board deliberating on shutting the unit; Lal 26 when he took over; fixes (reliability,
  new technology, dealer/service network).
- Business Standard (page: first published 25 Mar 2017; lead said 17 Mar = URL id) CONFIRMED: in 2000 the Eicher board
  was about to decide on shutting down or selling; he believed in the product; dealer visits for feedback, new engine,
  revamped dealerships, owners' rides; within a decade low capacity use became a capacity constraint.
- FY2025 10,09,900 CONFIRMED (Free Press Journal + Autocar Professional, both 1 Apr 2025, = company release); Eicher's
  results count 10,02,893 (BS 14 May 2025) not used, as briefed. FY2024 9,12,732 not in opened pages: not used.
- Added: FY2026 12,38,659 (release via BikeAdvice 2 Apr 2026) and 12,27,977 (Eicher filing 22 May 2026, primary PDF):
  shown as "12 LAKH+".

## Progress
- [x] facts.py (asserts), script.json (scratch 144/make_script.py + fact_notes.json), beats lint 0 warnings
- [x] pronunciation test (scratch 144/vtest, medium.en beam 5): all fine; "lakh" heard as "lock" without a prompt and as
      "lakh" with one; "The next year" heard "A next year" -> line 10 re-worded "A year later".
- [x] fonts: Barlow Condensed Black (paint) / Bold (noteb), Overpass Bold (roadb, static instance); LICENSES.txt
- [x] photo: assets/photos/royal_enfield_bullet350_bw.jpg (iMorpheus, CC BY 2.0, Flickr 1919205202) -> photos.json P01
- [x] voice (Chatterbox): first build 40.73 s. Whisper medium.en on the whole narration heard "Eiger's" and "Siddharth
      Allal" -> spoken respellings (captions keep the real spelling): line 4 "Aisher's board ..." (Eicher as said in
      India, eye-sher), line 5 "Siddharth Lal, then twenty-six, believed in the bike and took charge" (Hindi
      pronunciation); both re-voiced (--only T04_fork,T05_lal, KEEP_TAKES=1). Line 5's take is the same Chatterbox
      generation re-trimmed from 0.04 s before a 0.002 onset (the standard trim cut into the soft S: "Zitharth").
      FROZEN: 40.66 s. small.en (audio/voice_check.json, rebuilt by scratch 144/tools/small_check.py: chatterbox_film
      --only overwrote it): 1.00 on 9 lines; 4 0.91 ("Aischer's" = the respelling), 5 0.89 ("leaved" for "believed"; medium
      hears it right), 9 0.94 (lakh digits). medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 9 lines; 4 0.91
      (heard "Eicher's": the real name), 9 0.94 ("10,999,900": lakh grouping), 10 0.89 ("lakh" written "lack").
      Whole final mix (medium.en beam 5): word for word apart from number formatting. words.json written.
- [x] make_board.py (scree, tarmac, wear, relief), scene.py, probes of every line, strips (pull-back, dive), edge check 0,
      glyphs none missing
- [x] make_score.py, final_steps.sh (music 0 dB), meta.json + credits.md (scratch 144/make_meta.py)
- [x] final #1 (1222 frames, render 378 s): 25 frames (scratch 144/r1-r4.png): clean; empty scan no run (lowest 4.8 in
      the dive); seam mean 0.51/255 p99 2.0. Fixes: whooshes quieter and off line edges (as 143), slow push on the
      pull-back, line 5 re-voiced (above), edge fixes.
- [x] final #2 (1220 frames): 25 frames (scratch 144/s1-s4.png), crops2.png (top band / caption band): clean; empty scan no
      run; seam mean 1.06/255 p99 4.0 (grain). Whole-mix check found the two name issues above -> re-voice, final #3.
- [x] final #3 (1217 frames, 40.57 s, 1080x1920; render ~6.5 min + captions 84 s): 24 frames (scratch 144/t1-t3.png),
      close crops (close3.png): clean; every number re-read against facts.py; edge check 0; glyphs none missing;
      near-empty scan no run; loop seam mean 1.05/255, p99 3.0 (grain). Mix -15.0 LUFS; ducked music stem -28 LUFS;
      whole mix (medium.en beam 5) word for word apart from number formatting.
- [x] on-screen literals pinned to facts.py after the render (DECADE_TXT, PACE_TXT): identical strings, film unchanged.
- [x] film_spec.py -> pipeline/specs/144_royal_enfield_comeback.json, output/144_royal_enfield_comeback.mp4 (96 MB, = the
      captioned final), output/144_royal_enfield_comeback_thumb.png (1.70 MB; thumb_t 1.0 = the hook at rest,
      thumb_cut 0.66: hook re-centred, soft edges)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/144_royal_enfield_comeback/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Script (12 lines, 123 spoken words, one take per line)
1 Barely 2,000 bikes a month. That was Royal Enfield around 2000. / 2 A third of what its factory could make. / 3 The
bikes kept breaking down. The business lost money. / 4 Eicher's board was deciding: shut it down, or sell it. /
5 Siddhartha Lal, then 26, believed in the bike and took charge. / 6 He went to dealers to hear from buyers. / 7 Then: a
new engine, revamped showrooms, rides for owners. / 8 Within a decade, demand outgrew the factory. / 9 In the year to
March 2025, it sold 10,09,900 motorcycles. / 10 Over 40 times the old pace. A year later: over 12 lakh. / 11 Lesson: a
losing product with loyal fans may be worth fixing, not killing. / 12 Remember where this one started: (loops into 1)

## Layout (scene.py)
Road: 6 legs (x -1400..1400, each climbing 260) joined by hairpins of radius 1380/1050/1150/1330/1000; the text of
lines 3-8 sits in the gaps (gap_box). Hook below leg 0 (y 300..3950). Lights: 1,010 at road arc length (i+0.5)*D_LIGHT
(D = road length / 1,010); the first 24 always on; sweep on from L(9)+0.15 to 'ten', off top-down during the dive.
Top area above leg 5: the L9/L10 number block, then the lesson (prayer flags only from the end of line 10).
Camera: beat() per line (band_safe holds), whole-mountain pull-back on 'ten' to E(10), lesson, glide (zoom dips to 0.30)
to the frame-0 key, last 0.6 s held with the wobble cancelled (as 128-143).

## Look: THE HIGH PASS
A Himalayan switchback road at night: dark scree slope under a cold moon, six hairpin legs of tarmac with white edge
dashes, black-and-white parapet blocks and chevron boards on the bends, white kilometre stones with yellow caps,
yellow road-sign boards, prayer flags at the pass. Words are painted on the rock in road-line yellow and white
(Barlow Condensed Black, a highway-sign face). TRUE SCALE: 1 headlight = 1,000 motorcycles a year: 24 lights around 2000,
72 places of capacity, 1,010 lights in FY2025 fill every bend.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/144/
