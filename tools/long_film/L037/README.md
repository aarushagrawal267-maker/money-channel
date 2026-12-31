Durable copy of the L037_retirement_number stage helper scripts (from scratchpad/L037/tools and scratchpad/L037/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L037/; if the scratchpad is gone, copy this folder back there
(*.py -> scratchpad/L037/tools, facts/ -> scratchpad/L037/facts, names.txt / script_voiced.json / script_frozen.json /
voice_hash.txt -> scratchpad/L037/) and run make_est37.py only if you need an estimated-timing scratch copy (it symlinks the
film's code).

Stage 1 (30 Dec 2026):
  make_script37.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen)
  heroes37.py          hero / typed of every line (1-25 built, 26-110 PLAN); asserts text / spoken / gap unchanged against
                       script_voiced.json; then run make_beats.py
  notes37.py           fact_notes (same assert)
  assemble_facts37.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 197-754, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta37.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py builds it
                       (re-run after any timing change; it keeps meta.json's lead / tail / thumb_t)
  set_tail37.py        sets meta.json tail so the end screen is exactly the last 16 s from L(108) - 0.4
  chtable37.py         the chapter table for STATE.md
  make_est37.py        a scratch copy with an ESTIMATED timing (probe it with L037_PROJECT=scratchpad/L037/est)
  name_test37.py       the pronunciation test (names.txt; tts-venv python)
  checks37.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at
                       1080p with L037's cap heights, OVER overlaps): python3 checks37.py PROJECT T0 T1 [step]
  rule437.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  splice37.py          re-voice ONE line and splice it into its take (tts-venv python; ALWAYS REQUIRE=word), then
                       KEEP_TAKES=1 voice + set_tail37.py + KEEP_TAKES=1 voice + word_times.py
  medium_check.py      Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; ids to merge)
  sheet37.py, still37.py, strips.py, frames.py   1080p sheets, one 1080p still (optionally cropped), camera-move strips,
                       frames from a video
  line_retest35.py, merge_vc.py, word_mask35.py, landcheck35.py, times35.py   generic helpers copied from L035 / L036
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  script_voiced.json, script_frozen.json   the voiced / frozen script (the reference for the asserts)
  voice_hash.txt       md5 of the frozen voice files

Stage 2 (30 Dec 2026, chapters II-III):
  insert_block37_s2.py facts/stage2_block.py -> facts.py between "# >>> STAGE-2 BLOCK BEGIN" / "# <<< STAGE-2 BLOCK END",
                       above the "later stages" line; asserts everything outside the block is stage 1's facts.py byte for
                       byte (md5); re-running replaces the block in place
  heroes37_s2.py       hero / typed of lines 26-58 (asserts id / text / spoken / gap_after of all 110 lines against
                       script_voiced.json); then run make_beats.py
  facts/stage2_block.py  the source of the STAGE-2 BLOCK

Stage 3 (30 Dec 2026, chapters IV-V):
  insert_block37_s3.py facts/stage3_block.py -> facts.py between "# >>> STAGE-3 BLOCK BEGIN" / "# <<< STAGE-3 BLOCK END",
                       above the "later stages" line; asserts everything outside the block is stage 2's facts.py byte for
                       byte (md5 539c9d2e...); re-running replaces the block in place (stage 4: copy it as
                       insert_block37_s4.py with this file's result as the protected base)
  heroes37_s3.py       hero / typed of lines 59-86 (asserts id / text / spoken / gap_after of all 110 lines against
                       script_voiced.json); then run make_beats.py
  facts/stage3_block.py  the source of the STAGE-3 BLOCK

Stage 4 (30-31 Dec 2026, chapter VI, the finale, sound, render, pipeline):
  insert_block37_s4.py facts/stage4_block.py -> facts.py between "# >>> STAGE-4 BLOCK BEGIN" / "# <<< STAGE-4 BLOCK END";
                       asserts everything outside the block is stage 3's facts.py byte for byte (md5 aea9f12c...);
                       re-runnable; writes atomically (temp + rename); optional argument: a dev copy's facts.py
  heroes37_s4.py       hero / typed of lines 87-110 (asserts id / text / spoken / gap_after of all 110 lines); then make_beats
  facts/stage4_block.py  the source of the STAGE-4 BLOCK;  items/stage4_items.py  the items appended to items.py
                       (Lever, TrimRow, ShareTubes, DashTubes, Glint, GlowBox)
  cuekinds37.py        the items' own sound cues counted by item class and kind (for finale.py's VOICE table)
  camcmp37.py, pixcmp37.py   two builds compared before the render's cut (camera / focus per frame; pixels at 1080p)
  mix_check35.py       Whisper medium.en (beam 5) on the final mix line by line (L036's; WT=<threads> env added)
  measure_desc37.py    the description as pipeline/upload.py build_body builds it (with the chapters), in bytes
The film folder holds the rest: chapters/ch06.py, chapters/finale.py (+ _sound), make_sfx.py, make_score.py, mix_final.py,
burn_captions_end.py, render_final.py.
  line_retest37.py     Whisper medium.en on ONE line of the mix and of the bare voice in four windows (masking vs decoder chance)
  review37.py          review sheets from out/final.mp4 (24 evenly spaced frames, the stations, the turns, the end screen)
  endcheck35.py        (L036's) the right 40 % of the frame in the end-screen window: the largest local edge (type 100+, grain ~10)
