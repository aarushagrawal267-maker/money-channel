Durable copy of the L039_rupee_vs_dollar stage helper scripts (from scratchpad/L039/tools and scratchpad/L039/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L039/; if the scratchpad is gone, copy this folder back there
(*.py -> scratchpad/L039/tools, facts/ -> scratchpad/L039/facts, names*.txt / script_voiced.json / script_frozen.json /
voice_hash.txt -> scratchpad/L039/). Most are adapted from tools/long_film/L038/ (same usage).

Stage 1 (31 Dec 2026):
  make_script39.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen). PS = "pie-say" is
                       how the voice says "paise" (the pronunciation test)
  heroes39.py          hero / typed of every line (1-24 built, 25-97 PLAN) and the 15 fact_notes; asserts text / spoken /
                       gap unchanged against script_voiced.json; then run make_beats.py (0 warnings)
  assemble_facts39.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 250-815, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta39.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py builds it
                       (re-run after any timing change; it keeps meta.json's lead / tail / thumb_t)
  set_tail39.py        sets meta.json tail so the end screen is exactly the last 16 s from L(96) - 0.4
  chtable39.py         the chapter table for STATE.md
  make_est39.py        a scratch copy with an ESTIMATED timing (probe it with L039_PROJECT=scratchpad/L039/est)
  name_test39.py       the pronunciation test (names.txt, names2.txt; tts-venv python)
  checks39.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at
                       1080p with L039's cap heights: Martel Sans 0.68, Eczar 0.65, Martel 0.76, Kalam 0.74; OVER overlaps):
                       python3 checks39.py PROJECT T0 T1 [step]
  rule439.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  splice39.py          re-voice ONE line and splice it into its take (tts-venv python; ALWAYS REQUIRE=word), then
                       KEEP_TAKES=1 voice + set_tail39.py + KEEP_TAKES=1 voice + word_times.py
  medium_check.py      Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; ids to merge)
  sheet39.py, still39.py, strips.py, frames.py   1080p sheets, one 1080p still, camera-move strips, frames from a video
  line_retest35.py, merge_vc.py, word_mask35.py, landcheck35.py, times35.py   generic helpers (L035-L038)
  measure_desc39.py    the description measured as pipeline/upload.py build_body builds it
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  splice_chain.sh      the stage-1 re-voice chain (lines 1, 13, 22: splice, re-split, set_tail, word_times, medium.en)
  names.txt, names2.txt, script_voiced.json, script_frozen.json, voice_hash.txt   the name tests, the voiced / frozen
                       script, md5s of the frozen voice files
Later stages: copy L038's insert_block38_s2.py pattern (insert_block39_sN.py with this stage's facts.py as the protected
base: its md5 is in STATE.md) and heroes39.py (heroes39_sN.py for your lines).

Stage 2 (31 Dec 2026):
  insert_block39_s2.py puts facts/stage2_block.py into facts.py between "# >>> STAGE-2 BLOCK BEGIN" / "# <<< STAGE-2 BLOCK END"
                       (above the "later stages" line); asserts everything outside the block equals stage 1's facts.py (md5
                       774160bc...). Re-running replaces the block in place. Stage 3: copy it as insert_block39_s3.py with
                       stage 2's md5 as the protected base (see STATE.md) and the STAGE-2 block left as it is
  facts/stage2_block.py  the STAGE-2 BLOCK (every on-screen string of II-III; quotes asserted word for word)
  heroes39_s2.py       hero / typed of lines 25-51 (asserts the voice fields against script_voiced.json); then make_beats.py
  tw39.py              text widths in world px with the film's fonts: python3 tw39.py "condb:72:SOME TEXT" ...

Stage 3 (31 Dec 2026):
  insert_block39_s3.py puts facts/stage3_block.py into facts.py between "# >>> STAGE-3 BLOCK BEGIN" / "# <<< STAGE-3 BLOCK END"
                       (below the STAGE-2 block, above the "later stages" line); asserts everything outside the block equals
                       stage 2's facts.py (md5 f100aa66...). Re-running replaces the block in place. Stage 4: copy it as
                       insert_block39_s4.py with stage 3's md5 (in STATE.md) as the protected base
  facts/stage3_block.py  the STAGE-3 BLOCK (every on-screen string of IV-V and the 3D/3E note; quotes asserted word for word)
  heroes39_s3.py       hero / typed of lines 52-80 (asserts the voice fields against script_voiced.json); then make_beats.py

Stage 4 (31 Dec 2026):
  insert_block39_s4.py puts facts/stage4_block.py into facts.py between "# >>> STAGE-4 BLOCK BEGIN" / "# <<< STAGE-4 BLOCK END"
                       (below the STAGE-3 block, above the "later stages" line); asserts everything outside the block equals
                       stage 3's facts.py (md5 7a1c8537...); argv[1] = another facts.py (the dev copy). Re-running replaces it
  facts/stage4_block.py  the STAGE-4 BLOCK (every on-screen string of VI and the finale; the RBI's 4 Dec 2026 words asserted;
                       PAYOFF_OVERRIDE for U6)
  items/stage4_items.py  the stage-4 items appended at the END of items.py (Cushion, Rod, Glint, GlowBox, HabitRail, CutNum)
  heroes39_s4.py       hero / typed of lines 81-97 (asserts the voice fields against script_voiced.json); then make_beats.py
  camcmp39.py, pixcmp39.py  camera / pixel comparison of two builds before the render cut (the placeholder vs the real ch. 6)
  review39.py          review sheets from the final render (24 frames, the stations, chapter VI, the turns, the end screen)
  endcheck35.py        the end-screen check (the right 40 % from end_screen.start)
  mix_check35.py       Whisper medium.en (beam 5) on the final mix, line by line (soundfile -> numpy)
  measure_desc39s4.py  the final description as pipeline/upload.py build_body builds it (with the chapters file)
  cuekinds38.py        the items' own sound cues counted by item class and kind (for finale._sound's VOICE table)
