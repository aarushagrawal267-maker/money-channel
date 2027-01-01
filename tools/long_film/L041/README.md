Durable copy of the L041_home_loan stage helper scripts (from scratchpad/L041/tools and scratchpad/L041/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L041/; if the scratchpad is gone, copy this folder back there
(*.py / *.sh -> scratchpad/L041/tools, facts/ -> scratchpad/L041/facts, names*.txt / script_voiced.json / script_frozen.json /
voice_hash.txt -> scratchpad/L041/). Most are adapted from tools/long_film/L040/ (same usage).

Stage 1 (31 Dec 2026):
  make_script41.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen); prints the words per
                       take (spelled-out acronyms "E M I" counted as one word)
  heroes41.py          hero / typed of every line (1-26 built, 27-94 PLAN) and the fact_notes; asserts text / spoken / gap
                       unchanged against script_voiced.json; then run make_beats.py (0 warnings)
  assemble_facts41.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 253-843, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta41.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py builds it
                       (re-run after any timing change; it keeps meta.json's lead / tail / thumb_t)
  set_tail41.py        sets meta.json tail so the end screen is exactly the last 16 s from L(93) - 0.4
  chtable41.py         the chapter table for STATE.md
  make_est41.py        a scratch copy with an ESTIMATED timing (probe it with L041_PROJECT=scratchpad/L041/est);
                       make_hybrid41.sh + the part1 trick (stage 1 only: real take-1 timing while the rest was voicing)
  name_test41.py       the pronunciation test (names.txt; tts-venv python)
  chatterbox41.py      a copy of tools/chatterbox_film.py whose word check treats a spelled-out acronym ("E M I", "R B I",
                       "S B I's", "N B F Cs") as ONE word (Whisper writes "EMI"): the original retried every acronym line 4 times.
                       Run: /home/user/tts-venv/bin/python chatterbox41.py films/L041_home_loan > films/L041_home_loan/audio/chatterbox.log
                       then KEEP_TAKES=1 tools/film_build.sh films/L041_home_loan voice
  checks41.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at 1080p
                       with L041's cap heights: Sarala 0.709, Poppins 0.705 / 0.701, Tiro 0.70; OVER overlaps):
                       python3 checks41.py PROJECT T0 T1 [step]
  rule441.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  splice41.py          re-voice ONE line and splice it into its take (tts-venv python; ALWAYS REQUIRE=<word>; the acronym fix),
                       then KEEP_TAKES=1 voice + word_times.py
  medium_check41.py    Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; ids to merge)
  merge_vc.py, line_retest35.py, word_mask35.py, landcheck35.py, times35.py, endcheck35.py   generic helpers (L035-L040)
  sheet41.py, still41.py, strips.py, frames.py   1080p sheets, one 1080p still, camera-move strips, frames from a video
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  names.txt, script_voiced.json, script_frozen.json, voice_hash.txt   the name test, the voiced / frozen script, md5s of the
                       frozen voice files
Later stages: copy L040's insert_block40_s2.py pattern (insert_block41_sN.py with the previous stage's facts.py as the protected
base: its md5 is in STATE.md; markers "# >>> STAGE-N BLOCK BEGIN" / "# <<< STAGE-N BLOCK END" above the "later stages" line) and
heroes41.py (heroes41_sN.py for your lines, asserting the voice fields against script_voiced.json).

Stage 2 (1 Jan 2027 UTC; chapters II-III):
  insert_block41_s2.py facts/stage2_block.py -> facts.py between "# >>> STAGE-2 BLOCK BEGIN" / "# <<< STAGE-2 BLOCK END"
                       above the "later stages" line; asserts everything outside the block equals stage 1's facts.py
                       (md5 2fb8a8973b032eacdceade6b2658128d); re-running replaces the block in place
  heroes41_s2.py       hero / typed of lines 27-51 (typed built from facts.py); asserts id / text / spoken / gap_after of all
                       94 lines against script_voiced.json; then make_beats.py (0 warnings)
  facts/stage2_block.py  the source of the STAGE-2 BLOCK

Stage 3 (1 Jan 2027 UTC; chapters IV-V):
  insert_block41_s3.py facts/stage3_block.py -> facts.py between "# >>> STAGE-3 BLOCK BEGIN" / "# <<< STAGE-3 BLOCK END"
                       above the "later stages" line; asserts everything outside the block (the STAGE-2 block included) equals
                       stage 2's facts.py (md5 b131cadb269feacdd4b06b1c4388877c); re-running replaces the block in place
  heroes41_s3.py       hero / typed of lines 52-75 (typed built from facts.py); asserts id / text / spoken / gap_after of all
                       94 lines against script_voiced.json; then make_beats.py (0 warnings)
  facts/stage3_block.py  the source of the STAGE-3 BLOCK

Stage 4 (1 Jan 2027 UTC; chapter VI, the finale, sound, the render, the upload files):
  insert_block41_s4.py facts/stage4_block.py -> facts.py between "# >>> STAGE-4 BLOCK BEGIN" / "# <<< STAGE-4 BLOCK END"
                       above the "later stages" line; asserts everything outside the block (the STAGE-2 / STAGE-3 blocks
                       included) equals stage 3's facts.py (md5 ef4c13ad35cb7d6aeeda1398d5801cd2); optional argv[1] = another
                       facts.py (a scratch copy); writes atomically (tmp + rename: a render worker never reads half a file)
  heroes41_s4.py       hero / typed of lines 76-94 (typed built from facts.py); asserts the voice fields of all 94 lines
                       against script_voiced.json; optional argv[1] = a film folder; then make_beats.py (0 warnings)
  facts/stage4_block.py  the source of the STAGE-4 BLOCK
  times41.py           L / E of lines and W of words from kit.Timing: times41.py PROJECT A B [line:word[#nth] ...]
                       (W is a SUBSTRING match: "six" finds "twenty-six" first, "two" finds "twenty-two": use #1)
  hdsheet41.py         1080p frames from the film code, scaled, on one sheet: hdsheet41.py PROJECT OUT.jpg t1,t2 [cols] [w]
  review41.py          review sheets from the final render (24 evenly spaced frames, stations, VI, the turns, the end window)
  landvid41.py         before / at / after crops of the render around landing words (the Land rule on the video)
  camcmp39.py, pixcmp39.py (L039/L040; scratch paths set to scratchpad/L041/s4)   camera and pixels of two builds before a cut
  mix_check35.py, endcheck35.py   Whisper medium.en on the final mix, line by line; the end screen's right 40 % measured
The film folder holds stage 4's own scripts: render_final.py (the split render), make_sfx.py, make_score.py, mix_final.py,
burn_captions_end.py (see STATE.md "Done (stage 4)").
