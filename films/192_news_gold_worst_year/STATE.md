# 192_news_gold_worst_year: FINISHED (2 Jan 2027 UTC)

Weekly NEWS Short (pillar news, badge MONEY NEWS). Airs Sun 3 Jan 2027 22:30 IST (17:00 UTC, noon ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief192.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/192/.
Research (done, not redone): pipeline/specs/192_news_gold_worst_year_research.py + _sources.md. Not uploaded,
not scheduled, not committed.
Title: "Why Did Gold Fall 17% in 2026? Worst Year Since 2013" (52 characters).

## Look: THE ASSAY BENCH AT DAWN
A refinery assay lab's black soapstone bench from straight above in the first light: rosy window panes, the muffle
furnace glowing at the head of the bench, fire-clay crucibles, bone-ash cupels, steel tongs, a steel rule, gold
bars, cream assay slips, two real photos laid down like prints. Type is cut into the soapstone and filled: cream
lime, gold leaf (the question, gold's figures), oxide red (the drop), verdigris green (savers). Fonts: Anton (head),
Archivo Black (fig), Archivo Narrow 700/600 (lab/labs), IBM Plex Mono (slip), Source Serif 4 (minutes recreation).
TRUE SCALE: one ounce as one gold bar on a steel rule from $0 (ticks every $1,000): $4,318 long; the saw cut
leaves 82.8% ($3,577); the lost 17% stays as a red dashed ghost.

## Progress
- [x] facts.py (copied constants + source comments, asserts), make_script.py -> script.json (123 words, 12 lines),
      beats lint 0 warnings; photos P01 gold_bars_stack (Brian Giesen, CC BY 2.0), P02 federal_reserve_eccles_building
      (pedrik, CC BY 2.0); recreation R01 (the minutes)
- [x] fonts copied from films 152/156 (see fonts/LICENSES.txt), make_board.py textures
- [x] voice (Chatterbox, 40.40 s): small.en (audio/voice_check.json) 1.00 on 11 lines, line 11 0.97 ("30th" for
      "thirtieth": right); medium.en beam 5 (audio/voice_check_medium.json) 1.00 on 9 lines, line 7 0.92 ("U.S." /
      "10-year": formatting), line 9 0.90 ("cost" for "costs": the s runs into "less"; small.en heard "costs"),
      line 11 0.97. VOICE FROZEN. word_times.py -> audio/words.json
- [x] scene.py: probes (3 rounds, every line) + strips (D->E whip, the I->A glide): fixed photo credits (now ink
      on the print borders), rate-bar labels, rule figures crowding, decor at the frame edges, slab seam through
      the hook question, the E arrow (now a red ring round 5.06%)
- [x] make_score.py (D-minor pulse, struck steel, chisel/taps/saw/weight/furnace), final_steps.sh; mix -14.9 LUFS,
      true peak -1.8 dBFS
- [x] make_meta.py -> meta.json + credits.md (title 52 chars, description 3.9 KB, 6 localisations <= 60)
- [x] final #1 (437 s render, 1210 frames, 40.35 s): 18 frames (scratch fin1/, fin1_a.jpg, fin1_b.jpg) + full-res
      crops (crop1.jpg, crop2.jpg). noise_scan 0/161; loop seam 2.84 raw / 1.05 blurred. Near-empty scan flagged
      17.0-18.9 s (line 6: gold's crucible alone at a wide framing) -> line 6 now pushes in on gold's crucible and 0%,
      line 7 pulls back to both; the 5.06% placeholder waits for line 7; stray tongs at the frame edge removed; the
      slip's punch hole no longer touches "SPOT"; description uses the photos' own titles
- [x] final #2 (572 s render, 1210 frames, 40.35 s, 1080x1920): 21 frames (scratch fin2/, fin2_a.jpg, fin2_b.jpg)
      + full-frame crops (crop3.jpg): clean. Near-empty scan: none. noise_scan 0/160 (final_captions.mp4 and the
      output mp4). Loop seam 2.84/255 raw, 1.05 blurred (grain). Mix -14.9 LUFS, true peak -1.8 dBFS. Every
      on-screen figure re-read against facts.py: -17%, $4,318, $3,577, $0-$5,000 rule, 3.50-3.75% / 3.75-4.00% /
      4.00-4.25%, 0.25 points, 0%, 5.06%, +4.7%, -15%, 7.25%, 6.15%, and the dates (31 Dec 2025 / 31 Dec 2026
      closes, 16 Sep / 9 Dec 2026, 30 Dec 2026, 24 Dec 2026, 8-9 Dec 2026)
- [x] thumbnail: thumb_t 1.0, thumb_cut 1.0 (0.665 compared: black bands and seams above / below the re-centred
      hook); 810x1440, 1.31 MB
- [x] film_spec.py -> pipeline/specs/192_news_gold_worst_year.json, output/192_news_gold_worst_year.mp4 (81 MB, = the
      captioned final), output/192_news_gold_worst_year_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 +
      final_captions.mp4 kept
- After the final: the last literal on-screen strings ("YEAR-END 2026", "31 DEC 2025" / "CLOSE", "10-YEAR" /
  "US TREASURY", the yield note) now come from facts.py (same strings, asserted; the render is unchanged).

To rebuild sound + film: films/192_news_gold_worst_year/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 1.0 1.0 and tools/film_spec.py. audio/medium_check.py is a copy of 123's. No shared tool was
changed. Commit audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives (not done: the brief
says no commits).
