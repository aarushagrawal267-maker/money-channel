Durable copy of the L036_scam_1992 stage helper scripts (from scratchpad/L036/tools and scratchpad/L036/facts). Paths inside
point at /tmp/claude-0/s/304593061043/scratchpad/L036/; if the scratchpad is gone, copy this folder back there (tools/ ->
scratchpad/L036/tools, facts/ -> scratchpad/L036/facts, script_voiced.json -> scratchpad/L036/script_voiced.json) and run
make_est36.py only if you need an estimated-timing scratch copy (it symlinks the film's code).

Stage 1 (29 Dec 2026):
  make_script36.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen)
  heroes36.py          hero / typed of every line (1-27 built, 28-109 PLAN); asserts text / spoken / gap unchanged against
                       script_voiced.json; then run make_beats.py
  notes36.py           fact_notes (same assert)
  assemble_facts36.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 237-740, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta36.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py builds it
                       (re-run after any timing change; it keeps meta.json's lead / tail / thumb_t)
  set_tail36.py        sets meta.json tail so the end screen is exactly the last 16 s from L(108) - 0.4
  chtable36.py         the chapter table for STATE.md
  make_est36.py        a scratch copy with an ESTIMATED timing (probe it with L036_PROJECT=scratchpad/L036/est)
  name_test36.py       the pronunciation test (names.txt, names2.txt; tts-venv python)
  checks36.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at
                       1080p with L036's cap heights, OVER overlaps): python3 checks36.py PROJECT T0 T1 [step]
  rule436.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  splice36.py          re-voice ONE line and splice it into its take (tts-venv python; REQUIRE=word), then KEEP_TAKES=1
                       voice + word_times.py
  medium_check.py      Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json)
  sheet36.py, strips.py, still35.py, frames.py, line_retest35.py, merge_vc.py, word_mask35.py, landcheck35.py, times35.py
                       generic helpers copied from L035 (1080p sheets, strips, stills, frames from a video, one line in four
                       windows, voice-check merge, word masking, crops where figures land, word times)
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  script_voiced.json   the voiced script (the reference for the asserts)

Stage 2 (29-30 Dec 2026, chapters II-III):
  heroes36_s2.py       hero / typed of lines 28-55 (what ch02 / ch03 build); asserts id / text / spoken / gap_after of all 109
                       lines against script_voiced.json; then run make_beats.py

Stage 3 (30 Dec 2026, chapters IV-V):
  heroes36_s3.py       hero / typed of lines 56-87; facts/stage3_block.py (a copy of facts.py's STAGE-3 BLOCK)

Stage 4 (30 Dec 2026, chapter VI, the finale, sound, render, upload files):
  heroes36_s4.py       hero / typed of lines 88-109 (what ch06 / finale build); same asserts; then run make_beats.py
  still36.py           1080p stills of a project at given times (optionally a crop)
  camcmp36.py          camera / focus / stream front of two builds compared frame by frame before a cut (render_final.py)
  pixcmp36.py          two builds pixel-compared at given frames (1920x1080)
  measure_desc36.py    the description as pipeline/upload.py builds it (L035's, this film's output path)
  checks_lib.py        (updated) visible_texts skips an item whose type faded (type_fade, the finale's lift-off)
  facts/stage4_block.py, items/stage4_items.py   copies of facts.py's STAGE-4 BLOCK and items.py's stage-4 section
  From L035 (already here): camcmp35.py, endcheck35.py (the end screen's right 40 %), mix_check35.py (Whisper medium.en on
  the final mix), word_mask35.py (per-word masking), measure_desc35.py (the description as upload.py builds it),
  cuekinds35.py (the items' own cue kinds), vsheet35.py (frames from a video on a sheet).
  The film's own stage-4 scripts live in the film folder: render_final.py, make_score.py, make_sfx.py, mix_final.py,
  burn_captions_end.py (and chapters/finale.py's _sound builds the cue list).
