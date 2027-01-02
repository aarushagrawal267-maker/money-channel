# 196_average_stock_return_10_percent: FINISHED (2 Jan 2027 UTC)

NEW topic (pillar markets, currency USD). Airs Mon 25 Jan 2027 06:30 IST (Sun 24 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief196.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/196/
(histretSP.xls copy in dl1/, xlrd in pylib/, scripts/). Not uploaded, not scheduled, not committed.
Title: "Average Stock Market Return: 10%, but Rarely in One Year" (56 characters; the brief's own example shape).

## Research (2 Jan 2027): see facts.py docstring
- histretSP.xls downloaded 2 Jan 2027 (Last-Modified 24 Aug 2026, data 1928-2025; the Jan 2027 update is not online).
  All 98 returns in facts.py as a table written by script; asserts rebuild 10.02% / 11.85% (= the file's own rows),
  4 in 8.00-12.00% (1968, 1993, 2004, 2016), 26 < 0%, 36 > 20%, min 1931 -43.84%, max 1954 +52.56%.
- Pre-1957: Damodaran's FAQ ("back fill ... other indices of large market cap companies") + S&P DJI milestones (90-stock
  index 1926, S&P 500 4 Mar 1957; spglobal.com 403 -> read via search results) + the file's raw index levels.

## Look: THE CHALK CELLAR BY CANDLELIGHT
A wine cellar cut into pale chalk, seen straight on at night, warm candle pools and cool dark between. Every word and
figure is fire-branded into oak (planked signs, a barrel head, wine-crate ends): ember flash, cools to char, smoke wisp.
Small print on cream cellar tags (Courier Prime), brass shelf plates. TRUE SCALE: one oak rack, one bottle per year
1928-2025 (98), each on the shelf of its return (25 shelves of 4 points, aligned so 8-12% is one shelf); capsules red
wax (loss), gold foil (>20%), tin (between), the year stamped on each.

## Progress
- [x] facts.py (asserts), make_script.py -> script.json (116 words, 12 lines), beats lint 0 warnings
- [x] fonts (fonts/LICENSES.txt), make_board.py textures (wall, oak, paper, char, rshadow, disc)
- [x] voice v1 (42.2 s): small.en 1.00 x12; medium.en: line 9 "wild ears" -> line 9 rewritten ("...but the years
      behind it are wild:"), take T01_data re-voiced (same seeds for the other lines)
- [x] voice v2 (42.2 s): small.en 1.00 on all 12 lines; medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 11,
      line 2 0.93 ("S&P" for "S and P": formatting). VOICE FROZEN. word_times.py -> audio/words.json
- [x] scene.py first build; probes p1-p4 (scratch 196/): fixed frame-0 ember colour, B width/gaps, signs under the rack
      (z), away windows (A tag, B1, B2 texts, 4 OF 98 in the close-up), own Spot item under the caption band, L6 frame
      edges placed in gaps, top band solid, L9 = back to the 10% barrel, L12 on the lesson plank
- [x] make_score.py, final_steps.sh, make_meta.py (meta.json + credits.md)
- [x] probes p5-p7 + strips (the big moves); margin checker (scratch 196/scripts/checks.py, items' text_rows at
      1080x1920 while the camera rests): A texts away on the rack views, L10 frames with edges in gaps (plaques inside),
      1928 tag string along the shelf board, header narrowed; only rack rows fading under the top/bottom bands remain
- [x] sound: mix -15.0 LUFS, peak -2.0 dBFS, music stem -33.3 LUFS; noise_scan 0/168 on the mix
- [x] final #1 (903 s render, 1263 frames, 42.10 s): 21 frames (scratch 196/fin1/, fin1_a.jpg, fin1_b.jpg), crops
      (crop_top.jpg). noise_scan 0/167; loop seam 1.91/255; no near-empty stretch. Found: tags swinging across the
      branded type (B1 tag over "S&P 500 1928-2025", the 11.85% tag over "10.0%") -> no swings, a short drop; half-faded
      "ghost" rows and the rack header under the top band -> top band solid to 6.6% / clear at 7.8%, rack views snap a
      shelf boundary to 7.8% (never a plaque's), L5 via frame edges, the header's type away during L5-L6
- [x] final #2 (874 s render, 1263 frames, 42.10 s, 1080x1920, 30 fps): 24 frames (scratch 196/fin2/, fin2_a.jpg,
      fin2_b.jpg) + full-res crops (crop2.jpg): clean. noise_scan 0/167 (final_captions.mp4 and the output mp4); loop
      seam 1.92/255 (grain); no near-empty stretch; mix -15.0 LUFS, peak -2.0 dBFS, music stem -33.3 LUFS. Every
      on-screen string comes from facts.py (asserted): 1928-2025, 10%, 10.0%, 11.85%, 98, 4 OF 98, 26, 36, +20% / 0%,
      the 25 shelf bands, the 98 capsule years, 1928 +43.8%, 1931 -43.8%, -43.8% TO +52.6%, 1931 TO 1954, data to 2025
- [x] make_meta.py 1.0 1.0 -> meta.json + credits.md; film_spec.py -> pipeline/specs/196_average_stock_return_10_percent.json,
      output/196_average_stock_return_10_percent.mp4 (= out/final_captions.mp4), output/..._thumb.png (810x1440, 1.52 MB,
      thumb_t 1.0 = the hook frame, thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav, audio/sfx_base.wav); out/final.mp4 +
      final_captions.mp4 kept

- [x] REVISION (coordinator review, 2 Jan 2027): two on-screen echoes of the narration removed (skill rule 3): line 3
      "WITH DIVIDENDS" / "BEFORE INFLATION" -> "DIVIDENDS REINVESTED" (on "dividends") / "INFLATION NOT SUBTRACTED" (on
      "inflation"), two lines on the crate (B2 now 2760 tall); line 12 "THE RANGE BEHIND 10.0%" -> "ITS FULL RANGE". The
      by-eye + checker scan (scratch 196/scripts/echo.py: all visible type in reading order, so split and word-by-word
      text counts) also found the barrel's "10% A YEAR" under line 1's "about 10% a year" -> "10% PER YEAR" (and B2's
      unit likewise). Left on purpose: the hook tag's "BEFORE INFLATION" (never on screen during line 3), the capsule
      years (the data). script.json and the audio untouched (its "typed" fields still list the old strings).
- [x] final #3 (689 s render, 1263 frames, 42.10 s): 29 frames every 1.5 s looked at by eye (scratch 196/fin3/,
      fin3_a.jpg, fin3_b.jpg, fin3_crops.jpg): no typed 3-word run of the narration; echo.py: only the hook tag's "BEFORE
      INFLATION" (lines 1, 2, 9, 10, never line 3) and the capsule years; margins checker unchanged. noise_scan 0/167;
      mix -15.0 LUFS, peak -2.0 dBFS; loop seam 1.93/255. film_spec.py re-run: spec, output mp4 (= final_captions.mp4)
      and thumbnail fresh (810x1440, 1.52 MB; the hook frame now reads 10% PER YEAR). Intermediates deleted.

To rebuild sound + film: films/196_average_stock_return_10_percent/final_steps.sh, then python3 make_meta.py 1.0 1.0 and
tools/film_spec.py. audio/medium_check.py is a copy of 123's. No shared tool was changed. Commit audio/takes, audio/*.json,
narration and fonts/ so the frozen voice survives (not done: the brief says no commits).
