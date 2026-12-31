Durable copy of the L040_amul stage helper scripts (from scratchpad/L040/tools and scratchpad/L040/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L040/; if the scratchpad is gone, copy this folder back there
(*.py -> scratchpad/L040/tools, facts/ -> scratchpad/L040/facts, names*.txt / script_voiced.json / script_frozen.json /
voice_hash.txt -> scratchpad/L040/). Most are adapted from tools/long_film/L039/ (same usage).

Stage 1 (31 Dec 2026):
  make_script40.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen). DALAYA =
                       "Duh-laa-ya" is how the voice says "Dalaya" (the name test)
  heroes40.py          hero / typed of every line (1-23 built, 24-95 PLAN) and the 14 fact_notes; asserts text / spoken /
                       gap unchanged against script_voiced.json; then run make_beats.py (0 warnings)
  assemble_facts40.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 263-807, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta40.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py builds it
                       (re-run after any timing change; it keeps meta.json's lead / tail / thumb_t)
  set_tail40.py        sets meta.json tail so the end screen is exactly the last 16 s from L(94) - 0.4
  chtable40.py         the chapter table for STATE.md
  make_est40.py        a scratch copy with an ESTIMATED timing (probe it with L040_PROJECT=scratchpad/L040/est)
  name_test40.py       the pronunciation test (names.txt, names2.txt; tts-venv python; NT=threads)
  conv_scene.py (+ scene_doc.txt)   made scene.py from L039's scaffold (stage 1 only; do not re-run)
  checks40.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at
                       1080p with L040's cap heights: Hind Vadodara 0.67, Baloo Bhai 2 0.61 fig / 0.63 head, Rasa 0.58;
                       OVER overlaps): python3 checks40.py PROJECT T0 T1 [step]
  rule440.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  splice40.py          re-voice ONE line and splice it into its take (tts-venv python; ALWAYS REQUIRE=word), then
                       KEEP_TAKES=1 voice + set_tail40.py + KEEP_TAKES=1 voice + word_times.py
  medium_check.py      Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; ids to merge)
  sheet40.py, still40.py, strips.py, frames.py   1080p sheets, one 1080p still, camera-move strips, frames from a video
  line_retest35.py, merge_vc.py, word_mask35.py, landcheck35.py, times35.py, endcheck35.py   generic helpers (L035-L039)
  measure_desc40.py    the description measured as pipeline/upload.py build_body builds it
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  names.txt, names2.txt, script_voiced.json, script_frozen.json, voice_hash.txt   the name tests, the voiced / frozen
                       script, md5s of the frozen voice files
Later stages: copy L039's insert_block39_s2.py pattern (insert_block40_sN.py with the previous stage's facts.py as the
protected base: its md5 is in STATE.md) and heroes40.py (heroes40_sN.py for your lines).
  splice40.py also takes CHOOSE=medium (pick the attempt medium.en heard best; used for line 95) and a seed offset
  (argv 2). splice_chain.sh .. splice_chain4.sh: the stage-1 re-voice chains (lines 2, 32, 34, 59, 71, 95), each followed by
  KEEP_TAKES=1 re-splits, set_tail40.py, word_times.py and medium.en on the re-voiced lines. names3.txt: the "Amul" respelling
  test ("Amool" / "Uh-mool" heard "Amul" by both models; "Amul Dairy says" heard "Amaldari").

Stage 2 (31 Dec 2026):
  insert_block40_s2.py facts/stage2_block.py -> facts.py's STAGE-2 BLOCK (between "# >>> STAGE-2 BLOCK BEGIN" / "# <<< STAGE-2
                       BLOCK END", above the "later stages" line); asserts everything outside it equals stage 1's md5
                       ca571d1be331a0dd8242925006a0116a; re-running replaces the block in place
  heroes40_s2.py       hero / typed of lines 24-51 (asserts text / spoken / gap_after / id of all 95 lines against
                       script_voiced.json); then run make_beats.py (0 warnings)
  itemtest40.py        render items alone on plain clay (python3 itemtest40.py OUT.png "[I.BuffaloTop(700,700,900,0)]"):
                       a quick look at a new item without building the film
Stage 3: copy insert_block40_s2.py as insert_block40_s3.py with STAGE2's facts.py md5 (in STATE.md) as the protected base and
the block markers renamed; copy heroes40_s2.py as heroes40_s3.py for lines 52-77.

Stage 3 (31 Dec 2026):
  insert_block40_s3.py (+ facts/stage3_block.py: the STAGE-3 BLOCK; protected base = stage 2's facts.py md5
                       045e55e38c3087920d85c1aefac4d12b: everything outside the STAGE-3 markers, the STAGE-2 BLOCK included)
  heroes40_s3.py       hero / typed of lines 52-77 (chapters IV-V); asserts the voice fields against script_voiced.json;
                       then run make_beats.py (0 warnings)

Stage 4 (31 Dec 2026):
  insert_block40_s4.py (+ facts/stage4_block.py: the STAGE-4 BLOCK; protected base = stage 3's facts.py md5
                       3d59d600772e91e9e027971c4f355ae3: everything outside the STAGE-4 markers; FACTS=<path> targets a copy;
                       writes atomically)
  heroes40_s4.py       hero / typed of lines 78-95 (chapter VI and the finale); asserts the voice fields; writes atomically
  items/stage4_items.py the items stage 4 appended to items.py (WashedPrints, YardWall, GlowBox, Glint, CanIcon)
  review40.py          review sheets from the final render (24 frames, the stations, VI, the turns, the end window)
  camcmp39.py, pixcmp39.py   (from L039) camera / pixel comparison of two builds before the render cut
  mix_check35.py       Whisper medium.en (beam 5, soundfile -> numpy) on the final mix, line by line, with the bare voice
  cuekinds38.py        the items' own sound cues counted by item class and kind
  measure_desc40s4.py  the final description measured as pipeline/upload.py build_body builds it (with the chapters)
  The film folder holds the stage-4 pipeline: render_final.py (chunked, resumable render), make_score.py, make_sfx.py,
  mix_final.py, burn_captions_end.py; chapters/finale.py holds the sound plan (_sound).
