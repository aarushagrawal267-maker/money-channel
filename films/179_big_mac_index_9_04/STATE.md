# 179_big_mac_index_9_04: FINISHED (29 Dec 2026)

NEW topic (pillar markets, currency USD). Airs Wed 20 Jan 2027 18:30 IST (Wed 20 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief179.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/179/.
Not uploaded, not scheduled, not committed.
Title: "Big Mac Index: Same Burger, $9.04 vs $2.38. Why?" (48 characters; the working title).
Length 43.0 s (final_captions.mp4, 1289 frames), 122 spoken words, 13 lines.

## Look: THE FLAT-TOP AFTER CLOSE
A burger joint's long black-steel flat-top griddle seen from above after closing, scraped clean, under amber heat
lamps: seasoned steel with brushed grain and faint heat tint; a chrome order rail with paper order tickets
(handwritten in pencil); white grease-pencil words and figures on the steel; stylised burgers (no logo, no box
art) and patties. TRUE SCALE: 1 patty = $1 (rows of 9.04 / 6.22 / 2.45 / 2.38 patties, India's golden chicken);
$9.04 = 3.8 Indonesian Big Macs (four burgers, the fourth cut at 80%). One real photo (a Big Mac, pointnshoot,
CC BY 2.0, cropped to the burger) clipped to the rail in the hook.

## Research (29 Dec 2026): facts.py docstring
- Primary: The Economist's own data (github.com/TheEconomist/big-mac-data, output-data/big-mac-raw-index.csv,
  July 2026 edition, 54 rows; copies in scratch 179/src/). US $6.22, CH $9.04, ID $2.38 (cheapest), TW $2.42,
  IN $2.45. Mirror datahub (Dec 9 2026, 'July 2026 update') and Calcalist / CNBC Indonesia / JNS (Aug 2 2026) agree.
- Dropped: 'Israel second most expensive' (JNS): 5th of 54 in the data. Replaced: India 'about $2.62' (WPR, a 2025
  table) -> $2.45. Hook: Indonesia (not Taiwan) is $2.38.
- economist.com refuses this machine (WebFetch + search); 1986 from Calcalist, CNBC Indonesia, The Week.

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (122 words, 13 lines, 5 takes); beats lint 0
- [x] voice (Chatterbox) run 1: small.en 1.00 on all 13 lines (audio/voice_check.json); timeline 42.97 s;
      medium.en beam 5 (audio/voice_check_medium.json): 1.00 x11, line 4 0.86 ('U.S.' token), line 10 0.88
      ('Rupia' spelling); every number heard right ($9.04, $2.38, 1986, 2026, $6.22, 45%, 62%, $2.45, 4) ->
      VOICE FROZEN; word_times.py -> audio/words.json
- [x] fonts (fonts/LICENSES.txt), make_board.py (steel, check paper, wax mask, burger layers, patties, spatula),
      scene.py; photo P01 via tools/film_photo.py (crop 0.19,0.04,0.90,0.79)
- [x] probes p1-p5 + strips (scratch 179/): fixed prices colliding in the hook (smaller, VS on the names line),
      photo credit overflowing (bigger print), '->' tofu in Kalam (now '='), $9.04 vs +45% collision (pct on the
      label line, no 'VS US'), dashed placeholders floating before their rows (t_in per row), patty ghost past the
      right margin (D 360 / pitch 372), INGREDIENTS label missing, spatula on the text, W(4,'six') matched
      'twenty-six' (nth=1), half-empty frames on lines 3-5 and 10 (tickets slide in at once; all four row names +
      empty lanes from line 4; dashed burger slots on line 10)
- [x] make_score.py (kick, rim, shaker, sine bass, vibes, bell; sizzles, squeaks, scratches, thuds), final_steps.sh;
      sound-only run: mix -14.9 LUFS, music stem -32.8 LUFS, noise_scan 0/171 on audio/mix.m4a
- [x] make_meta.py -> meta.json + credits.md (thumb 1.6 / 1.0 provisional)
- [x] final #1 (1289 frames in 283 s): 24 frames (scratch 179/fin1_r0-2.jpg), crops (crops1.jpg); noise_scan
      0/171; edge audit (scratch 179/tools/edges.py) 0 issues. Found: line 11 one lone line for ~1.2 s (added the
      rate itself, $1 = RP 18,065, on 'exchange'); plate seams crossing patty rows (removed); RP 43,000 touching the
      ticket edge (max_w); column 2 re-laid (G 0, F 5400, E9 10900, E8 16700) so G and F never share space
- [x] final #2: 27 frames (scratch 179/fin2_r0-3.jpg), crops (crops2.jpg). Found: CHEAPEST OF 54 / MAHARAJA MAC
      touching the dashed outline of the last patty (now placed after the full circle + 120)
- [x] final #3 (1289 frames in 289 s): 18 frames (fin3_r0-1.jpg) + crops (crops3.jpg) clean; noise_scan 0/171;
      mix -15.0 LUFS; loop seam 2.86/255 mean (grain only); edge audit 0 issues; every figure from facts.py,
      each lands on/after its word (dashes before)
- [x] thumbnail: thumb_t 1.6, thumb_cut 0.67 (re-centred hook, soft fade, no seam; 1.0 left the fixed lines and an
      empty bottom); output/179_big_mac_index_9_04_thumb.png 810x1440, 1.48 MB
- [x] film_spec.py -> pipeline/specs/179_big_mac_index_9_04.json, output/179_big_mac_index_9_04.mp4 (= out/final_captions.mp4,
      86.1 MB), output/179_big_mac_index_9_04_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/179_big_mac_index_9_04/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 1.6 0.67 and tools/film_spec.py. make_score.py merges the small sounds into audio/sfx.wav (24-bit,
round-trip asserted; build_sfx's own output kept as audio/sfx_base.wav). audio/medium_check.py is a copy of 123's.
No shared tool was changed. Commit audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives.
Check: the January 2027 Big Mac index may come out before 20 Jan; if it does, the July 2026 figures are no longer the
latest (every on-screen figure is labelled JUL 2026).
