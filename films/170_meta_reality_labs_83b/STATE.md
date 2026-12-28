# 170_meta_reality_labs_83b: FINISHED (28 Dec 2026)

NEW topic (pillar business, currency USD). Airs Sun 17 Jan 2027 06:30 IST (Sat 16 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief170.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/170/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "How Much Has Meta Lost on the Metaverse? $83.6 Billion" (54 characters, the working title).

## Look: THE VIEWPORT AFTER HOURS
A 3D-modelling viewport left open at night, seen through its isometric camera: a graphite ground plane with an
isometric grid, faint red/green axis lines, cool pools of viewport light, matte voxel blocks (loss red, profit green,
revenue cyan, clay grey), orange selection outlines, a move gizmo, dashed wireframes for geometry not built yet, a
reference-image plane for the one photo, a generic clay VR headset model; type in Space Grotesk and JetBrains Mono.
TRUE SCALE hero: 1 block = $1 billion. Six towers of Reality Labs' yearly operating losses at exact heights (83.575
blocks), a 2.207-block revenue column beside 2025, Meta's 2025 net income as a 60.458-block green wall vs the
19.193-block red wall, and a dashed 2026 wall of the same size (outlook 'similar to 2025 levels').

## Progress
- [x] research DONE: every lead confirmed from Meta's own releases (FY2021-FY2025 Q4 releases + newsroom rename post);
      facts.py asserts the $83,575M sum; Outlook's 13.71/17.72 are truncations -> 13.72/17.73 (Meta)
- [x] make_script.py -> script.json (125 words, 14 lines, 4 takes); meta.json (preliminary); photos.json P01 =
      assets/photos/facebook_hq_sign_menlo_park (Anthony Quintano, CC BY 2.0)
- [x] fonts: Space Grotesk 700/600/500 (fig/lab/labm), JetBrains Mono 700/500 (monob/mono), fonts/LICENSES.txt
- [x] voice v1 FROZEN (42.84 s timeline, 125 words): early phrase test was killed (CPU shared with an L031 ffmpeg
      encode, 2 s/step), so the full build served as the test. small.en: all 1.00 except line 1 0.67 = only
      "Meta's" heard "metas" (apostrophe token); medium.en beam 5 (audio/voice_check_medium.json): all 14 lines 1.00.
      words.json written. Takes in audio/takes/ (commit them so the voice survives a machine change)
- [x] look THE VIEWPORT AFTER HOURS; make_board.py (floor, shadows, blob); scene.py v1 with rest-frame edge audit
      (scratch 170/tools/edges.py: rows cut at frame edges, top 7%, band, right 12%, overlaps) -> 0 issues;
      probes p1-p3, strips (scratch 170/)
- [x] make_score.py (A minor ~95 bpm: fan air, analog pad, sine sequencer, a glassy pip per block landing pitched by
      tower, sub hits, riser into the twist, warm lesson chords, last bar rests), final_steps.sh, make_meta.py ->
      meta.json (thumb 1.6 / 1.0 for now), credits.md
- [x] audit (scratch 170/tools/audit.py): every on-screen figure from facts.py, each lands on/after its word
- [x] final #1 (1285 frames, render 337 s + captions 62 s; -15.0 LUFS): 27 frames (scratch 170/fin1_a.jpg,
      fin1_b.jpg) + close crops (crops1.jpg): clean margins/band/top; loop seam 2.8/255 mean, 0.6 after 6 px blur.
      Found: E ('START WITH A SMALL TEST') dim (light pools were placed for the old layout) -> pools from the cluster
      boxes; the photo credit had shrunk to ~10 px (max_w) -> two lines under the rename date
- [x] final #2 (1285 frames, 42.83 s; render 348 s + captions 84 s; -15.0 LUFS): 29 frames (scratch 170/fin2_a.jpg,
      fin2_b.jpg): clean (no text cut at the edges at rest, caption band empty, top margin clear, every figure lands
      on/after its word, E lit). Loop seam 2.8/255 mean, 0.6 after a 6 px blur (grain only)
- [x] thumbnails compared (scratch 170/thumbs.jpg, cut 0.67 vs 1.0): the re-centred one shows dark bands/seams ->
      thumb_t 1.6, thumb_cut 1.0
- [x] film_spec.py -> pipeline/specs/170_meta_reality_labs_83b.json, output/170_meta_reality_labs_83b.mp4 (=
      out/final_captions.mp4, 93 MB), output/170_meta_reality_labs_83b_thumb.png (1.50 MB, 810x1440); upload body
      3,397 bytes (checked with pipeline/upload.build_body, nothing sent)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/170_meta_reality_labs_83b/final_steps.sh, then python3 make_meta.py 1.6 1.0 and
tools/film_spec.py. No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
Check: Meta's 2026 results (~late Jan 2027) land after the 17 Jan air date; every label says 2025 or earlier.
