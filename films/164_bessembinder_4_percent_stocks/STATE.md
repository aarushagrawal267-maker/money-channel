# 164_bessembinder_4_percent_stocks: FINISHED (27 Dec 2026)

NEW topic (pillar markets, currency USD). Airs Fri 15 Jan 2027 06:30 IST (Thu 14 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief164.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/164/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "4% of Stocks Made All the Stock Market's Net Gain. Why?" (55 characters; the working title plus "Net", the
paper's own word: the 4% explain the net gain over T-bills, the other 96% still matched T-bills).

## Research (27 Dec 2026) -- details and quotes in facts.py
- JFE 2018 abstract (EconPapers): majority below 1-month T-bills; best 4% explain the net gain since 1926. CONFIRMED.
- Paper full text (ScienceDirect / SSRN) refused this machine: counts from the author's data file (ASU, as of
  31 Dec 2016: 25,332 companies, 14,663 negative, top 1,092 = 99.998%, top 90 = 50.15%, total $34.824 trillion) and
  ASU W. P. Carey News 17 Sep 2018 (58%, 1,092 = 4.3% of nearly 26,000 stocks, $35 trillion, 90 companies, 96%
  matched T-bills). "About 26,000" -> shown as 25,332 COMPANIES (data file), spoken "more than twenty-five thousand".
- ASU 12 Dec 2018 summary: opened (26,000 / five companies = 10%); background only.
- Morningstar caveat: 403 on both URLs, not supported by search excerpts: DROPPED.
- ASU's "90 companies, less than one-third of 1 percent" is arithmetically wrong (90/25,332 = 0.36%): not used.
- Added (computed, labelled ILLUSTRATION): 5 random picks from the 25,332 -> 80% chance none is in the top 1,092.

## Look: THE SLUICE AT FIRST LIGHT
A prospector's riverbed seen from above at dawn: wet slate-blue river gravel under a thin film of moving water,
weathered silver-pine sign boards with sign-painted cream letters and gold-leaf figures, steel gold pans, timber gauge
boards, and one long timber sluice box holding 25,332 pebbles (one per company, in the data file's order, best
first, 84 to a row): it fills from the head on "twenty-five thousand", the 14,663 below T-bills sink dark from the
bottom on "fifty-eight", the first 13 riffle rows (84 x 13 = 1,092) turn to gold nuggets on "four", the rest settle to
one flat grey on "together", the first 90 flare on "ninety". Fonts: Abril Fatface (fig), Barlow Condensed Bold (lab),
Barlow Semi Condensed SemiBold (note).

## Progress
- [x] research, facts.py, make_script.py -> script.json (116 words, 13 lines, 4 takes), beats lint 0 warnings
- [x] voice tests (scratch 164/voicetest, voicetest2): "Bessembinder" heard "Bethenbinder" (small + medium);
      respelled "Bessem-binder" in spoken -> heard "Bessembinder"
- [x] voice (Chatterbox): small.en all >= 0.87 (line 4 0.87 = the respelling, heard "Bessembinder"; line 8 0.80 =
      "altogether" for "all together"). medium.en beam 5: line 12 heard "you missed the winners" (0.91) -> re-worded
      "you miss every winner" (matches the on-screen 80% "none in the top 1,092") and re-voiced T04 only
      (--only T04_lesson + KEEP_TAKES=1): small 1.00/1.00, medium line 12 1.00, line 13 0.90 ("own not": same audio
      as v1, which medium heard "own that" in the full pass; clip-edge variance). 37.42 s. VOICE FROZEN.
      words.json written. audio/voice_check.json merges v1 (lines 1-11) and the re-voice (12-13).
- [x] make_board.py (gravel, timber, caustic, sluice fills sl0-sl3, shadows), scene.py, probes p1-p7 + strips1/2
      (scratch 164/): sluice contrast, camera holds on lines 6 and 9, TOP/90 planks above the sluice head (push-in to
      z 1.53), right-column planks fade before the push-in, winner-board notes vs marks, 90 flare above the walls +
      chevrons, blue empty sluice floor, horizontal brace leaders, winner notes print once in frame, loser board fades
      when the camera rides up
- [x] make_score.py, final_steps.sh, make_meta.py -> meta.json (55-char title, 2,724-byte description), credits.md,
      photos.json (no photos), fonts/LICENSES.txt
- [x] final #1, #2 (fixes above), #3 (1122 frames, render ~4.5 min + captions 66 s): 20 frames (scratch 164/fin3_a.jpg)
      + earlier 60 frames (fin1_*, fin2_*) + crops (crops1.jpg): clean. Mix -15.0 LUFS, peak -2.0 dBFS, music stem
      -35.8 LUFS. Loop seam 2.3/255 mean (grain only). Every on-screen figure audited (scratch 164/tools/audit.py):
      4, 25,332, 58, 1,092, 35, 96, 90, 80, 5, 0, -100, +100, +1,000, +10,000, 1926, 2016, 2018, 31 Dec, 17 Sep.
- [x] film_spec.py -> pipeline/specs/164_bessembinder_4_percent_stocks.json, output/164_bessembinder_4_percent_stocks.mp4
      (= out/final_captions.mp4, 107 MB), output/164_bessembinder_4_percent_stocks_thumb.png (1.76 MB, 745x1324;
      thumb_t 0.0 = the hook frame, thumb_cut 0.67: the hook re-centred; 0.72 cut the disclaimer, 1.0 left the hook
      high over a dark third: scratch 164/thumbs.jpg)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/164_bessembinder_4_percent_stocks/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
Check: the paper's own tables were not readable here (403); counts are from the author's data file and ASU's page.
The 58% (ASU, lifetime returns vs T-bills) and the sluice's dark share (data file, 14,663 = 57.9% with negative
lifetime wealth creation vs T-bills) are two measures that both round to 58%.
