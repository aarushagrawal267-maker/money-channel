# 150_buffett_coke_dividend: FINISHED (26 Dec 2026)

NEW topic (pillar founder, currency USD). Airs Sun 10 Jan 2027 06:30 IST (Sat 9 Jan, 8:00 pm ET).
Title: "Buffett's Coca-Cola Dividend: $1.3B In, $704M a Year" (52 chars, the working title).
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
Related long film L011_buffett later (this Short stands alone, different title). New Coke Short airs 4 Jan: New Coke not mentioned here.

## Research (26 Dec 2026)
- Berkshire Hathaway 2022 letter (signed 25 Feb 2023, berkshirehathaway.com/letters/2022ltr.pdf, curl + pdftotext):
  every lead CONFIRMED verbatim: Aug 1994 completed seven-year purchase of the 400 million shares "we now own",
  total cost $1.3B; dividend $75M (1994), $704M (2022), grew every year ("just as certain as birthdays"); Coke
  investment valued at $25B at year-end; a flat $1.3B (e.g. high-grade 30-year bond) -> "an unchanged $80 million or so".
- 1994 Chairman's letter (7 Mar 1995): 100,000,000 shares, cost $1,298,888k (corroborates $1.3B; 400M is the 2022
  count) -> on screen "400 MILLION SHARES, AS COUNTED IN 2022". "stake" re-worded to "shares" (Whisper heard "steak").

## Look: THE PROPAGATION HOUSE AT NIGHT
Glasshouse from straight above: galvanised mesh benches over dark damp concrete, black plug trays of peat, seedlings,
white plastic plant labels in grease pencil, a kraft seed packet (Fraunces print), magenta/white grow lights.
TRUE SCALE: 1 cell = $1M: the bed of 1,300 cells = the $1.3B cost; 1 seedling = $1M a year (704 in 2022 = more than
half the bed; 75 in 1994; 80 in the steel "bond" tray); $25B = 25,000 cells = 19 beds + 300 cells, lit on line 9.

## Layout (scene.py)
Seed packet 4700x3700 at the top (front = the hook; it turns over on line 3 to a printed back: DONE BUYING AUG 1994,
400 MILLION SHARES AS COUNTED IN 2022, BOUGHT OVER 7 YEARS, TOTAL COST $1.3B, 1 CELL = $1 MILLION, then line 8's
704 OF 1,300 = 54%; PAST EXAMPLE stamped on line 13, then it turns back to the front for the loop). Main bed 50x26 under
it (704 seedlings at frame 0, sink on line 3, 75 on line 5, regrow lines 6-7); two white cards on its empty half
(1994 $75M, 2022 $704M); grease half line under row 13. Bond tray (galvanised, 1,300 cells, 80 pale seedlings) under
the main bed. 19 value beds (18 + a 6-row part bed) on two benches left + under the bond; lights come on on line 9;
value sign $25B / 25,000 CELLS. Buffett photo + quote card above the left bench (line 6).
Camera rule: bed frames use `edge` (frame top through the packet's empty foot) so no packet text is cut while resting.

## Progress
- [x] facts.py (asserts), script.json (scratch 150/make_script.py), beats 0 warnings, fonts + LICENSES.txt, P01 photo
- [x] voice test (scratch 150/vtest, medium.en): numbers and names heard right; "stake" -> "steak" (re-worded)
- [x] voice v1 (Chatterbox): small.en 1.00 x13, 44.1 s, 122 spoken words. VOICE FROZEN.
- [x] medium.en check 1.00 x13 (audio/voice_check_medium.json); words.json written
- [x] make_board.py, scene.py, probes of every line (scratch 150/p1-p7.png), strips (scratch 150/strips1.jpg),
      scratch 150/tools/check.py (only the "$" descender box estimate overlaps; visually clear)
- [x] make_score.py, final_steps.sh, meta.json + credits.md (scratch 150/make_meta.py)
- [x] final #1 (619 s render): 24 frames + crops (scratch 150/fin1, fin1r): fixes: seedling legend on a white tag
      (line 5), line-12 GROWS / FLAT tags between the beds, brighter lit value beds
- [x] final #2: 28 frames + crops (scratch 150/fin2): clean except line 13 (the camera drifted in while the bond cards
      were still there: UNCHANGED cut by the caption band) -> a resting key until the cards leave
- [x] final #3 (1323 frames, render ~10 min + captions 92 s): 26 frames + crops (scratch 150/fin3): clean. Longest
      near-empty 0.63 s (the pull-back into line 9); loop seam 1.71/255 (grain). Whole mix medium.en: word for word.
      Mix -15.0 LUFS, peak -1.5 dBFS; ducked music -32.1 LUFS.
- [x] film_spec.py -> pipeline/specs/150_buffett_coke_dividend.json, output/150_buffett_coke_dividend.mp4 (99 MB =
      captioned final), output/150_buffett_coke_dividend_thumb.png (1.68 MB, 810x1440; thumb_t 1.6, thumb_cut 1.0:
      0.655 showed seams at the bench rails)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/150_buffett_coke_dividend/final_steps.sh, then tools/film_spec.py.
No shared tool changed.
Scratch: /tmp/claude-0/s/304593061043/scratchpad/150/ (make_script.py, make_meta.py, tools/, vtest/, dl/ = the letters)
