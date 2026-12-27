# 155_net_worth_median_vs_average: FINISHED (27 Dec 2026)

NEW topic (pillar money_math, currency USD). Airs Tue 12 Jan 2027 06:30 IST (Mon 11 Jan, 8:00 pm ET).
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
Title: "Average US Net Worth Is $1.24M. The Median? $215,900" (the working title). No related long film (checked films/L0*/meta.json).
Scratch: /tmp/claude-0/s/304593061043/scratchpad/155/ (src/ = copies of the sources).

## Research (27 Dec 2026)
- Fed press release 9 Oct 2026 (other20261009a.htm): real median net worth +2% to $215,900; real mean +7% to $1.24M. CONFIRMED.
- Fed report "Changes in U.S. Family Finances from 2022 to 2025" (Oct 2026, scf26.pdf), 2025 dollars (CPI-U-RS):
  Table 2: all families median 215.9k / mean 1,241.5k; under 35 median 33.0k (-23%); 75+ median 504.9k (+37%);
  35-44 155.6k, 45-54 253.7k, 55-64 411.9k, 65-74 431.3k; top 10% by net worth: mean 8,975.2k.
  Table A.2: net worth percentiles 2025: P25 27.9k, P50 215.9k, P75 812.8k, P90 2,539.2k.
- CBS News lead (9 Oct 2026, Aimee Picchi): "$504,000" for 75+ -> CHANGED to the Fed's own $504,900 (Table 2).
  Under-35 $33,000, -23%: CONFIRMED by the Fed report.

## Look: THE CHECK-UP ROOM AFTER HOURS (a children's clinic wall at night)
Eau-de-nil gloss wall striped by moonlight through a blind, rubber skirting, lino; white enamel height posts
(stadiometers) with dollar scales and black headpieces; ISOTYPE family pictograms; white wall lettering (Atkinson
Hyperlegible); patient wristbands as labels (IBM Plex Mono); a red marker line for the average; a growth-chart poster
(NET-WORTH-FOR-AGE CHART) and a NET WORTH CHECK-UP clipboard (Patrick Hand ballpoint). Red = average, blue = median,
amber = richest tenth. TRUE SCALE: height = net worth, 1 world px = $500 (median 432 px, average 2,483, top tenth 17,950).

## Progress
- [x] facts.py, script.json (scratch 155/tools/make_script.py), beats 0 warnings (120 words, 12 lines)
- [x] voice v1 (Chatterbox): small.en 1.00 x12, but medium.en heard line 1 "The African American family" (for "average
      American") and line 9 "under $35,000": re-worded 1 ("The average family in America ..."), 9/10 ("By age: under
      thirty-five, the median is ...", "At seventy-five and older, it's ..."), 12 ("compare yourself"), re-voiced
      --only T01_hook,T04_age,T05_lesson + KEEP_TAKES=1 voice: 39.90 s (timeline 39.81). small.en 1.00 x12 (merged
      audio/voice_check.json); medium.en beam 5 (audio/voice_check_medium.json) 1.00 x11, line 7 0.92 ("10th": spelling).
      All numbers heard right. VOICE FROZEN. words.json written. (v1 takes: scratch 155/takes_v1)
- [x] fonts + LICENSES.txt; make_board.py (wall, paper, lino)
- [x] scene.py; probes (scratch 155/p2-p6), strips of all big moves (scratch 155/strips.jpg + out/probe strips)
- [x] make_score.py, final_steps.sh, meta.json (scratch 155/tools/make_meta.py), credits.md, photos.json
- [x] final #1 (1194 frames, render 408 s): 23 frames (scratch 155/fin1/sheet.jpg). Fixes: line 6 opened on a near-empty
      wall (AVERAGE $1.24M now lands on 'average', the definition on 'adds'); the chart poster slid into the top of the
      line-8 frame (poster and form moved up 2,600 px, poster enters on L(9)+0.05); 'you?' showed only 0.3 s (now on
      'yourself'). Mix -15.0 LUFS, ducked music stem -34.0 LUFS; whole mix by medium.en beam 5: word for word.
- [x] final #2: 36 frames (scratch 155/fin2/sheet.jpg): the RICHEST 10% label slid out of the top edge during the slow
      pull-back after line 7 (now keys with va='top' hold it in frame).
- [x] final #3 (1194 frames, render 377 s + captions 56 s): 18 frames + crops (scratch 155/fin3/sheet.jpg, crops.jpg):
      clean. Longest near-empty 0.27 s (the climb); loop seam 1.56/255; bright pixels in the top 7 % only during whips;
      mix -15.0 LUFS, true peak -1.5 dBFS, ducked music -34.0 LUFS; whole mix by medium.en beam 5 (scratch
      155/mixcheck3.log): word for word except the spelling '10th'.
- [x] film_spec.py -> pipeline/specs/155_net_worth_median_vs_average.json, output/155_net_worth_median_vs_average.mp4
      (= out/final_captions.mp4, 80 MB), output/155_net_worth_median_vs_average_thumb.png (1.32 MB, 810x1440; thumb_t 6.6
      = question + $1.24M + $215,900 landed, thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/155_net_worth_median_vs_average/final_steps.sh, then tools/film_spec.py.
No shared tool changed.
