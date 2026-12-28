# 172_us_64_percent_world_stocks: FINISHED (28 Dec 2026)

NEW topic (pillar markets, currency USD). Airs Mon 18 Jan 2027 06:30 IST (Sun 17 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief172.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/172/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit
them so the frozen voice survives a machine change).
Title: "How Much of the World Stock Market Is American? 64.66%" (54 characters; the working title said 64%, the
factsheet says 64.66%, so the exact figure is used).

## Look: THE DEPARTURES HALL AT 3 A.M.
An airport departures hall after the last flight, straight on: smoked-oak acoustic slats with black felt gaps, cool
wall-wash scallops from ceiling downlights, black split-flap boards in brushed-aluminium frames (white flaps, the US in
signal yellow), hanging wayfinding signs. TRUE SCALE hero: a 100 x 100 flap wall, 1 flap = 0.01% of MSCI ACWI:
6,466 yellow = US 64.66%; the same wall flips to the world's people (420 = 4.2%) and to start-1989 (Japan 4,000,
US 2,900). Fonts: Sofia Sans Condensed (flaps), Public Sans (signs, notes).

## Progress
- [x] research: MSCI ACWI / EM / World / ACWI IMI / ACWI ex USA factsheets (30 Nov 2026), Census World Population Day
      2026, USAFacts, UBS Global Investment Returns Yearbook 2024 summary (all PDFs in scratch 172/src/); facts.py
- [x] early voice test (scratch 172/voicetest): 'But weights shift' heard 'But weight shift' -> 'But the mix changes.'
- [x] make_script.py -> script.json (119 words, 14 lines, 4 takes); beats lint 0 warnings
- [x] voice v1 (41.84 s timeline): small.en all 14 lines 1.00; words.json written
- [x] medium.en beam 5 (audio/voice_check_medium.json): all 1.00 except line 7 0.89 ('by their' heard 'buy their':
      a homophone, not a misreading) -> voice FROZEN
- [x] fonts (fonts/LICENSES.txt), make_board.py (slats, shadows), scene.py; probes p1-p3, strips s1-s3 (scratch 172/);
      edge audit (scratch 172/tools/edges.py) 0 issues on 349 rest samples; figure audit (172/tools/audit.py): every
      figure from facts.py, each lands on/after its word
- [x] make_score.py, final_steps.sh, make_meta.py -> meta.json (thumb 1.6 / 1.0 for now), credits.md
- [x] final #1 (1255 frames, render 462 s + captions 81 s; mix -15.0 LUFS, music stem -32.5): 27 frames
      (scratch 172/fin1_a.jpg, fin1_b.jpg), crops (crops1.jpg), loop seam 2.76/255 mean (grain). Found: India's cyan
      highlight still on the wall at the 1989 return; 1989 placeholders showed before their labels; the flap clatter
      sat in the ducked music stem (inaudible under the voice) -> moved to the effects track (make_score.py merges
      audio/flaps into sfx.wav, keeping build_sfx's own as sfx_base.wav)
- [x] thumbnails compared (scratch 172/thumbs.jpg): cut 0.67 keeps the hook centred -> thumb_t 1.6, thumb_cut 0.67
- [x] final #2 (render 472 s): 27 frames (fin2_a/b.jpg): clean; world-population date said 'JUL 1, 2026' (the 8.2
      billion is a July 2026 projection) -> 'JULY 2026'; number flaps cascade faster (stagger 0.018 s)
- [x] final #3 (render 465 s): 20 frames (fin3_a.jpg) + crops (crops3.jpg): clean; but during line 5 no date label
      was in frame (the wall footer is hidden on the list) -> 'MSCI ACWI COUNTRY WEIGHTS · NOV 30, 2026' over the list
- [x] final #4 (render 444 s): 22 frames (fin4_a.jpg): header/source swaps on the wall overlapped for ~0.15 s
      (both lines readable) -> each new line lands 0.2 s after the old one goes
- [x] final #5 (1255 frames, 41.83 s, render 449 s + captions 75 s; mix -15.2 LUFS, music stem -32.5 LUFS): 27 frames
      (fin5_a.jpg, fin5_b.jpg) incl. every wall swap: clean (no text cut at rest, caption band empty, top margin
      clear, every figure lands on/after its word); loop seam 2.74/255 mean (grain only)
- [x] film_spec.py -> pipeline/specs/172_us_64_percent_world_stocks.json, output/172_us_64_percent_world_stocks.mp4
      (= out/final_captions.mp4, 91.5 MB), output/172_us_64_percent_world_stocks_thumb.png (1.50 MB, 810x1440,
      thumb_t 1.6, thumb_cut 0.67)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/172_us_64_percent_world_stocks/final_steps.sh, then python3 make_meta.py 1.6 0.67 and
tools/film_spec.py. make_score.py merges the split-flap clicks into audio/sfx.wav (build_sfx's own output is kept as
audio/sfx_base.wav, so a re-run never doubles them). No shared tool changed (audio/medium_check.py is a copy of
films/123_start_early/audio/medium_check.py).
Check: the title says 64.66% (the working title said 64%); India's 1.56% is computed from two same-date MSCI
factsheets (labelled on screen and in the description); the 1989 figures are the DMS world index (Dimson, Marsh &
Staunton), not MSCI ACWI, and the same UBS PDF also says 45% 'by the start of the 1990s' on its Japan page.
