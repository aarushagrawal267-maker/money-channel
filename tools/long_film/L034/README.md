Durable copy of the L034_buy_a_stock stage helper scripts (from scratchpad/L034/tools, scratchpad/L034/facts and
scratchpad/L034/items). Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L034/; if the scratchpad is gone,
copy this folder back there (tools/ -> scratchpad/L034/tools, facts/ -> scratchpad/L034/facts, items/ ->
scratchpad/L034/items) and make the symlink scratchpad/L034/_kit -> films/_kit before use.

Stage 1 (29 Dec 2026):
  make_script34.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen)
  heroes34.py          hero / typed of every line (1-25 built, 26-106 PLAN); asserts text / spoken / gap unchanged
                       against script_voiced.json (copy it to scratchpad/L034/ first)
  notes34.py           fact_notes (same assert)
  assemble_facts34.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 233-679, verbatim) +
                       facts/film_block.py (do NOT re-run; later stages append their blocks to facts.py by hand)
  assemble_items34.py  built items.py from items/*.py + L033's generic items (stage 1 only; later stages edit items.py)
  make_est34.py        a scratch copy with an ESTIMATED timing (probe it with L034_PROJECT=scratchpad/L034/est)
  name_test34.py       the pronunciation test (names.txt; NT=threads)
  make_meta34.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py
                       builds it (re-run after any timing change)
  set_tail34.py        sets meta.json tail so the end screen is exactly the last 16 s from L(105) - 0.4
  chtable34.py         the chapter table for STATE.md
  checks34.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at
                       1080p with L034's cap heights, OVER overlaps): python3 checks34.py PROJECT T0 T1 [step]
  rule434.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  strips.py, sheet34.py, still34.py, view34.py, frames.py, frames_exact34.py   stills, strips, 1080p sheets, a forced
                       camera, frames from a video
  medium_check.py      Whisper medium.en, beam 5, on every line clip (audio/voice_check_medium.json)
  splice34.py          re-voice ONE line and splice it into its take (tts-venv python), then KEEP_TAKES=1 voice
  merge_vc.py, word_mask34.py, measure34.py   (copied from L033 for later stages: voice-check merge, word masking
                       against music / sfx, string widths)

Stage 2 (29 Dec 2026, chapters II-III):
  heroes34_s2.py       hero / typed of lines 26-56 (what chapters 2-3 build); asserts id / text / spoken / gap_after of all
                       106 lines against script_frozen.json and that nothing outside 26-56 changes; then run make_beats.py
  checks34.py, checks_lib.py   PATCHED: an item's texts_for_check(res, t) gets the time when it takes it (_tfc), so moving
                       or covered texts (items.Slip in a pile or sliding, StepLabel, FaceCard, ClockKeys) are checked where
                       they are; items without the t argument work as before. rule434.py uses checks_lib, so it follows.
  facts/stage2_block_s2.py   a copy of facts.py's STAGE-2 BLOCK (the block lives in facts.py; this is a copy, not a source
                       to re-assemble from)
  items/stage2_items_s2.py   a copy of items.py's stage-2 items section (same: items.py is the source)

Stage 3 (29 Dec 2026, the 3E fix and chapters IV-V):
  heroes34_s3.py       hero / typed of lines 57-85 (what chapters 4-5 build) and line 54's hero (3E's "????" year);
                       asserts id / text / spoken / gap_after of all 106 lines against script_frozen.json and that nothing
                       outside 54 and 57-85 changes; then run make_beats.py
  probe3e34.py         python3 probe3e34.py PROJECT OUT.jpg [t0 t1 step]: 3E's lower row, the cycle label and its year at
                       every step (default 204-220 s every 0.25 s) with a 720p crop sheet; prints WRONG for a year beside
                       the wrong cycle
  facts/stage3_block_s3.py   a copy of facts.py's STAGE-3 BLOCK (facts.py is the source)
  items/stage3_items_s3.py   a copy of items.py's stage-3 items section (items.py is the source)

Stage 4 (29 Dec 2026, chapter VI, the finale, sound, render, pipeline):
  heroes34_s4.py       hero / typed of lines 86-106 (what chapter 6 and the finale build); asserts id / text / spoken /
                       gap_after of all 106 lines against script_frozen.json and that nothing outside 86-106 changes; then
                       run make_beats.py
  cuekinds34.py        PROJECT: the items' own sound cues counted by (item class, cue kind), the engine's whooshes
  stills_png34.py      PROJECT OUTDIR t1,t2,...: 1080p PNG stills with the film's own camera (thumbnail candidates)
  mix_check34.py       Whisper medium.en (beam 5) on the FINAL MIX line by line (soundfile -> numpy -> faster_whisper);
                       lines under 0.97 also on the bare voice (from L033's mix_check33.py)
  endcheck34.py        VIDEO START END [step]: the right 40 % of the frame, the largest local edge per frame (end screen)
  vsheet34.py          VIDEO OUT.jpg t1,t2,... [cols] [tile_w]: frames from a video on one sheet (the review sheets)
  line_retest34.py     PROJECT LINE_ID [AUDIO]: Whisper medium.en on one line with four windows (chance or masking?)
  measure_desc34.py    SPEC_JSON CHAPTERS_TXT PUBLISH_AT: the description as pipeline/upload.py build_body builds it
  facts/stage4_block_s4.py, items/stage4_items_s4.py   copies of facts.py's STAGE-4 BLOCK and items.py's stage-4 items
                       (facts.py / items.py are the sources)
  (the film folder holds the stage-4 sound and render scripts: make_sfx.py, make_score.py, mix_final.py,
  burn_captions_end.py, render_final.py; STATE.md "Rebuild (stage 4's commands)")
