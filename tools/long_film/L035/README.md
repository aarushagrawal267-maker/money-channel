Durable copy of the L035_infosys stage helper scripts (from scratchpad/L035/tools, scratchpad/L035/facts and
scratchpad/L035/items). Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L035/; if the scratchpad is gone,
copy this folder back there (tools/ -> scratchpad/L035/tools, facts/ -> scratchpad/L035/facts, items/ ->
scratchpad/L035/items, script_voiced.json -> scratchpad/L035/script_voiced.json) and make the symlink
scratchpad/L035/_kit -> films/_kit before use (make_est35.py's scratch copy needs it).

Stage 1 (29 Dec 2026):
  make_script35.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen)
  heroes35.py          hero / typed of every line (1-17 built, 18-99 PLAN); asserts text / spoken / gap unchanged against
                       script_voiced.json; then run make_beats.py
  notes35.py           fact_notes (same assert)
  assemble_facts35.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 181-677, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  assemble_items35.py  built items.py from items/a_head.py, items/c_world.py, items/e_new.py + L034's generic items (line
                       ranges checked) (stage 1 only; later stages edit items.py directly)
  make_est35.py        a scratch copy with an ESTIMATED timing (probe it with L035_PROJECT=scratchpad/L035/est)
  name_test35.py       the pronunciation test (names.txt; NT=threads; tts-venv python)
  make_meta35.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py builds
                       it (re-run after any timing change)
  set_tail35.py        sets meta.json tail so the end screen is exactly the last 16 s from L(98) - 0.4
  chtable35.py         the chapter table for STATE.md
  checks35.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at
                       1080p with L035's cap heights, OVER overlaps): python3 checks35.py PROJECT T0 T1 [step]
  rule435.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  strips.py, sheet35.py, still35.py, view35.py, frames.py, frames_exact35.py, stills_png35.py   stills, strips, 1080p sheets,
                       a forced camera, frames from a video, PNG stills
  measure35.py         string widths in the film's fonts (L035_PROJECT=... to measure on a scratch copy)
  medium_check.py      Whisper medium.en, beam 5, on every line clip (audio/voice_check_medium.json)
  splice35.py          re-voice ONE line and splice it into its take (tts-venv python), then KEEP_TAKES=1 voice +
                       word_times.py
  merge_vc.py, word_mask35.py, line_retest35.py   (from L033 / L034: voice-check merge, word masking against music / sfx,
                       one line re-tested in four windows)

Stage 2 (29 Dec 2026):
  heroes35_s2.py       hero / typed of lines 18-49 (chapters 2-3 as built); asserts text / spoken / gap of all 99 lines
                       unchanged against script_voiced.json and nothing else touched; then run make_beats.py
  landcheck35.py       python3 landcheck35.py PROJECT OUT.jpg t:x0,y0,x1,y1 ...  1080p crops (fractions of the frame) at the
                       moments figures land: look for in-between values
  facts/stage2_block.py  a copy of facts.py's STAGE-2 BLOCK (appended by hand above the "later stages" line)

Stage 3 (29 Dec 2026):
  heroes35_s3.py       hero / typed of lines 50-78 (chapters 4-5 as built); asserts text / spoken / gap of all 99 lines
                       unchanged against script_voiced.json and nothing else touched; then run make_beats.py
  facts/stage3_block.py  a copy of facts.py's STAGE-3 BLOCK (appended by hand above the "later stages" line)

Stage 4 (29 Dec 2026):
  heroes35_s4.py       hero / typed of line 75 (the 5E fix) and lines 79-99 (chapter 6, the finale); asserts id / text /
                       spoken / gap of all 99 lines unchanged against script_voiced.json and nothing else touched;
                       python3 heroes35_s4.py [PROJECT], then make_beats.py
  times35.py           python3 times35.py PROJECT first last: line starts / ends and every word's heard time
  camcmp35.py          python3 camcmp35.py PROJECT_A PROJECT_B CUT_FRAME [FROM]: camera, focus and the chain identical before
                       a cut (each build in its own process): the proof that chapters 1-5 could be rendered before chapter 6
  cuekinds35.py        the items' own sound cues counted by (item class, cue kind)
  endcheck35.py        the right 40 % of a video from the end screen's start (largest local edge; grain ~7, type 100+)
  mix_check35.py       Whisper medium.en (beam 5) on the final mix, line by line (soundfile -> numpy), the bare voice too
                       where a line hears under 0.97
  line_retest35.py     one line of a mix in four windows (a mishearing stable or the decoder's chance?)
  vsheet35.py          frames from a video on one sheet (the 74 % and 60 % lines marked)
  measure_desc35.py    the description as pipeline/upload.py build_body builds it (chapters, photo credits), in bytes
  make_meta35.py       (updated) thumb_t = 9.25, the frame chosen on the render
  facts/stage4_block.py  a copy of facts.py's STAGE-4 BLOCK; items/stage4_items_s4.py  a copy of items.py's stage-4 items
The film folder holds the stage-4 sound and render scripts themselves: make_sfx.py, make_score.py, mix_final.py,
burn_captions_end.py, render_final.py (STATE.md "Rebuild (stage 4's commands)").
