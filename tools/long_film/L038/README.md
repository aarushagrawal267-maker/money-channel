Durable copy of the L038_maruti_800 stage helper scripts (from scratchpad/L038/tools and scratchpad/L038/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L038/; if the scratchpad is gone, copy this folder back there
(*.py -> scratchpad/L038/tools, facts/ -> scratchpad/L038/facts, names.txt / script_voiced.json / script_frozen.json /
voice_hash.txt -> scratchpad/L038/). Most are adapted from tools/long_film/L037/ (same usage).

Stage 1 (31 Dec 2026):
  make_script38.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen)
  heroes38.py          hero / typed of every line (1-22 built, 23-96 PLAN) and the fact_notes; asserts text / spoken /
                       gap unchanged against script_voiced.json; then run make_beats.py
  assemble_facts38.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 234-693, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta38.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py builds it
                       (re-run after any timing change; it keeps meta.json's lead / tail / thumb_t)
  set_tail38.py        sets meta.json tail so the end screen is exactly the last 16 s from L(95) - 0.4
  chtable38.py         the chapter table for STATE.md
  make_est38.py        a scratch copy with an ESTIMATED timing (probe it with L038_PROJECT=scratchpad/L038/est)
  name_test38.py       the pronunciation test (names.txt; tts-venv python)
  checks38.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at
                       1080p with L038's cap heights: Rajdhani 0.643, Big Shoulders Stencil 0.80, Courier Prime 0.58),
                       OVER overlaps): python3 checks38.py PROJECT T0 T1 [step]
  rule438.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  splice38.py          re-voice ONE line and splice it into its take (tts-venv python; ALWAYS REQUIRE=word), then
                       KEEP_TAKES=1 voice + set_tail38.py + KEEP_TAKES=1 voice + word_times.py
  medium_check.py      Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; ids to merge)
  sheet38.py, still38.py, strips.py, frames.py   1080p sheets, one 1080p still (optionally cropped), camera-move strips,
                       frames from a video
  line_retest35.py, merge_vc.py, word_mask35.py, landcheck35.py, times35.py   generic helpers copied from L035 / L036 / L037
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  names.txt, script_voiced.json, script_frozen.json, voice_hash.txt   the name test, the voiced / frozen script, md5s
Later stages: copy L037's insert_block37_sN.py pattern (insert_block38_sN.py with stage 1's facts.py as the protected base).

Stage 2 (31 Dec 2026):
  insert_block38_s2.py puts facts/stage2_block.py into facts.py between STAGE-2 BLOCK BEGIN / END markers, just above the
                       "later stages" line (re-running replaces it in place); asserts everything outside the block is
                       byte-identical to stage 1's facts.py (md5 ef52d4371288eb01054319efc3c77244). It finds the block in
                       ../facts/ (scratchpad layout) or ./facts/ (this folder).
  heroes38_s2.py       hero / typed of lines 23-47 as chapters/ch02.py and ch03.py build them; asserts id / text / spoken /
                       gap_after of all 96 lines against script_voiced.json; then run make_beats.py (0 warnings)
  facts/stage2_block.py  the source of facts.py's STAGE-2 BLOCK (every on-screen string of II-III; quotes and source dates
                       asserted against the research docstring)

Stage 3 (31 Dec 2026):
  insert_block38_s3.py puts facts/stage3_block.py into facts.py between STAGE-3 BLOCK BEGIN / END markers, just above the
                       "later stages" line (after the STAGE-2 block; re-running replaces it in place); asserts everything
                       outside the block is byte-identical to facts.py as stage 2 left it (md5 a7318d1631046b7e78733941bbc62867).
                       It finds the block in ../facts/ (scratchpad layout) or ./facts/ (this folder).
  heroes38_s3.py       hero / typed of lines 48-74 as chapters/ch04.py and ch05.py build them; asserts id / text / spoken /
                       gap_after of all 96 lines against script_voiced.json; then run make_beats.py (0 warnings)
  facts/stage3_block.py  the source of facts.py's STAGE-3 BLOCK (every on-screen string of IV-V; quotes and source dates
                       asserted against the research docstring)

Stage 4 (31 Dec 2026):
  insert_block38_s4.py puts facts/stage4_block.py into facts.py between STAGE-4 BLOCK BEGIN / END markers, just above the
                       "later stages" line (after the STAGE-3 block; re-running replaces it in place); asserts everything
                       outside the block is byte-identical to facts.py as stage 3 left it (md5 7dfd536833177b4f0b1b943684269d5e).
                       Takes the facts.py path as an optional argument (a scratch copy). It finds the block in ../facts/ or ./facts/.
  heroes38_s4.py       hero / typed of lines 75-96 as chapters/ch06.py and finale.py build them; asserts id / text / spoken /
                       gap_after of all 96 lines against script_voiced.json (optional project path argument); then make_beats.py
  facts/stage4_block.py  the source of facts.py's STAGE-4 BLOCK (every on-screen string of VI and the finale; quotes and
                       source dates asserted against the research docstring)
  items/stage4_items.py  the source of items.py's stage-4 section (Courier.repaint, wind_down, CityTiles, FlapBoard,
                       ProfitBars, RunCost, CautionPanel, Glint, GlowBox, LineGlow)
  tw38.py              text widths in L038's fonts (layout): python3 tw38.py FONT SIZE "text" ...
  cuekinds38.py        the items' own sound cues counted by item class and kind (for finale._sound's VOICE table)
  camcmp38.py, pixcmp38.py   two builds compared before the render's cut (camera / focus per frame; pixels at frames)
  review38.py          review sheets from the final render (24 frames, the stations, the turns, the end screen)
  endcheck35.py        the end-screen measurement (the right 40 %, largest local edge every 0.5 s)
  mix_check35.py       Whisper medium.en (beam 5, soundfile -> numpy) on the final mix, line by line (WT= threads)
  measure_desc38.py    the final description measured as pipeline/upload.py build_body builds it
