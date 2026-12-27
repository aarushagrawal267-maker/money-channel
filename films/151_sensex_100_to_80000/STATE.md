# 151_sensex_100_to_80000: FINISHED (27 Dec 2026)

NEW topic (pillar markets, currency INR). Airs Sun 10 Jan 2027 18:30 IST (Sun 10 Jan, 8:00 am ET).
Working title: "Sensex Explained: From 100 to 80,000 in 45 Years". Related long film L008_stock_market later (not its title).
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).

## Research (26-27 Dec 2026): see facts.py (sources, verbatim quotes, asserts) and script.json fact_notes
- Base 1978-79 = 100: RBI Handbook Table 182 (Aug 29, 2025), page id=23356 (lead link redirects to rbi.org.in home).
- Crossed 80,000 first time 3 Jul 2024 INTRADAY (high 80,074, close 79,987): Business Standard, Jul 3, 2024.
- 2008: down over 50% from Jan 2008 peak 21,207 (10,528 on Oct 10, 2008): Business Standard, Oct 10, 2008.
- Since (line 7, reworded 27 Dec after review): three separate past dips below 80,000, RBI Table 183 (Jul 31,
  2026; rows 2021-22 to 2026-27, the last filled Apr-Jun 2026): monthly avg Nov 2024 79,011.40 -> Dec 2024 80,187.59
  (above) -> Mar 2025 75,317.90 -> May 2025 81,327.90 (above) -> Jun 2026 75,604.20. The film says nothing about
  today's level (BSE close 82,179.20 on 24 Dec 2026 per the coordinator).
- 30 companies; reviewed twice a year; only 3 of the original 30 (Jan 1986) never left (Reliance, HUL, ITC):
  Business Standard, Jan 2, 2026.
- 800x and ~16%/yr: own arithmetic, 15.6-15.9% for any start inside 1978-79 (asserted).

## Look: THE MARIGOLD STALL AT NIGHT
Lime-washed blue wall of a flower-market stall; a painted bottle-green signboard (two-sided, turns over); a bamboo
pole; one lone marigold on the first thread (= the base 100) and a curtain of 32 x 25 marigolds (= 80,000, TRUE SCALE,
1 marigold = 100 points); kraft price tags with marker; a round coiled-wicker tray of 30 red roses (1 rose = 1 company);
a bare bulb. Fonts: Eczar ExtraBold (paint), Sarpanch Black (sign header), Pragati Narrow Bold (labels),
Permanent Marker (tags), Barlow Condensed (fixed lines).

## Progress
- [x] facts.py, script.json (scratch 151/make_script.py), beats 0 warnings, fonts + LICENSES.txt, photos.json (none)
- [x] voice tests (scratch 151/vtest, medium.en): "One hundred to eighty thousand" heard as 100,000 -> line 1 says
      "One hundred points, to eighty thousand"; "not the same thirty companies" phrased oddly -> "keep changing"
- [x] voice v1 (Chatterbox): small.en all lines >= 0.86; medium.en: line 7 "eighty thousand since" heard as
      "80,000 cents" -> re-worded "It has since slipped back below eighty thousand", re-voiced (--only T03_math,
      KEEP_TAKES=1 voice). VOICE FROZEN: 40.0 s, 116 spoken words, 12 lines.
      small.en (audio/voice_check.json, rebuilt for all lines by scratch 151/tools/small_check.py): 1.00 x11, line 3
      0.86 (Whisper writes "1978-79", so the spoken "to" is not counted). medium.en beam 5
      (audio/voice_check_medium.json): 1.00 x10, line 2 0.95 ("India Sensex"), line 3 0.86 (same "to"). words.json written.
- [x] make_board.py textures (wall, enamel, kraft, ink, bamboo, marigold atlas, rose atlas, wicker tray)
- [x] scene.py; probes of every line (scratch 151/p1-p4.png), strips of 9 camera moves (scratch 151/strips1.jpg),
      scratch 151/tools/check.py: no label outside the safe box at rest, no overlaps
- [x] make_score.py (tanpura drone, santoor, tabla pulse, bell; room), final_steps.sh
- [x] meta.json + credits.md (scratch 151/make_meta.py)
- [x] final #1 (1201 frames, render 499 s + captions 85 s): 24 frames + 12 full-res crops (scratch 151/fin1, fin1r,
      crops1-2.png, full4.png): longest near-empty 0.23 s, loop seam mean 1.14/255. Fixes: the lesson faded under the
      NOT A STOCK TIP stamp (ghost text) -> lesson leaves 0.5 s before 'stock'; the lone marigold half under the pole
      -> marigolds 17 px lower; a small "100" painted under the ringed lone marigold in the wide shots (frame 0, line 6,
      the loop's end)
- [x] final #2 (1201 frames, render 509 s + captions 69 s): 28 frames (scratch 151/fin2): clean. Longest near-empty
      0.20 s; loop seam mean 1.16/255 (grain). Whole mix heard by medium.en beam 5 (scratch 151/mixcheck.log): word for
      word. Mix -15.0 LUFS integrated; ducked music stem -27.9 LUFS.
- [x] film_spec.py -> pipeline/specs/151_sensex_100_to_80000.json, output/151_sensex_100_to_80000.mp4 (the
      captioned final, superseded by final #3), output/151_sensex_100_to_80000_thumb.png (1.73 MB, 810x1440; thumb_t 0.9, thumb_cut 1.0: 0.67
      showed the frame's dark top band as a hard edge and faint vertical streaks in the filled board)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

- [x] REVIEW FIX (27 Dec, coordinator): line 7 "It has since slipped back below 80,000" read as today's level ->
      "Since then, it has dipped below 80,000 more than once." (re-voiced --only T03_math, same Chatterbox settings;
      small.en + medium.en line 7: 1.00); the card is now DIPS SINCE JUL 2024 with three dated rows (Nov 2024 79,011,
      Mar 2025 75,318, Jun 2026 75,604), ABOVE IT IN DEC 2024 AND MAY 2025; the curtain dips three times (10, 47, 44
      marigolds wilt and freshen) and is fresh again off camera; music bed -3.5 dB (final_steps.sh --music-db -3.5);
      facts.py asserts, script.json, meta.json description updated. Voice now 41.0 s, 119 words.
- [x] final #3 (1227 frames, 40.9 s; make_score.py fix: i0 set before use): 20 frames (scratch 151/fin3): clean;
      longest near-empty 0.23 s; loop seam 1.80/255. Whole mix by medium.en beam 5: word for word. Mix -15.0 LUFS,
      true peak -1.5 dBFS, ducked music stem -31.5 LUFS (was -27.9). film_spec re-run: output mp4 (94.7 MB) = the
      captioned final; thumbnail unchanged (thumb_t 0.9, thumb_cut 1.0, 1.73 MB). Intermediates deleted again.

To rebuild sound + film: films/151_sensex_100_to_80000/final_steps.sh, then tools/film_spec.py.
No shared tool changed.
Scratch: /tmp/claude-0/s/304593061043/scratchpad/151/ (make_script.py, make_meta.py, parts/ = scene.py sources,
tools/ (probe.sh, check.py, review.py, crops.py, small_check.py, hits.py), vtest/, dl/ = the downloaded sources)
