Durable copy of the L042_india_salary stage helper scripts (from scratchpad/L042/tools and scratchpad/L042/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L042/; if the scratchpad is gone, copy this folder back there
(*.py / *.sh -> scratchpad/L042/tools, facts/ -> scratchpad/L042/facts, names.txt / script_voiced.json / script_frozen.json /
voice_hash.txt -> scratchpad/L042/). Most are adapted from tools/long_film/L041/ (same usage; "41" -> "42" in the names).

Stage 1 (1 Jan 2027 UTC):
  make_script42.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen); prints the words per
                       take and flags digits / banned words (today, now, currently, PLFS, MoSPI, CPI, ITR, we, our, I) in spoken
  heroes42.py          hero / typed of every line (1-25 built, 26-95 PLAN) and the fact_notes; asserts text / spoken / gap
                       unchanged against script_voiced.json; then run make_beats.py (0 warnings)
  assemble_facts42.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 185-653, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta42.py       writes meta.json from facts.py + timing and measures the description as pipeline/upload.py builds it
                       (re-run after any timing change; it keeps meta.json's lead / tail / thumb_t)
  set_tail42.py        sets meta.json tail so the end screen is exactly the last 16 s from L(93) - 0.4 (last line 95)
  chtable42.py         the chapter table for STATE.md
  make_est42.py        a scratch copy with an ESTIMATED timing (probe it with L042_PROJECT=scratchpad/L042/est)
  name_test42.py       the pronunciation test (names.txt; tts-venv python)
  chatterbox42.py      a copy of tools/chatterbox_film.py (L041's acronym-aware word check; harmless here: no acronyms spoken)
                       Run: nohup setsid /home/user/tts-venv/bin/python chatterbox42.py films/L042_india_salary > films/L042_india_salary/audio/chatterbox.log 2>&1 &
                       then KEEP_TAKES=1 tools/film_build.sh films/L042_india_salary voice
  checks42.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at 1080p
                       with L042's cap heights: Amiko 0.696, Kanit 0.644, Karma 0.677; OVER overlaps):
                       python3 checks42.py PROJECT T0 T1 [step]
  rule442.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line
  splice42.py          re-voice ONE line and splice it into its take (tts-venv python; ALWAYS REQUIRE=<word>), then
                       KEEP_TAKES=1 voice + word_times.py. TRAP: re-split (split_takes.py) between two splices in the SAME take:
                       splice42.py reads the line positions from audio/lines/split_report.json (see splice_chain42b.sh)
  splice_chain42.sh    the first re-voice chain (lines 21, 27, 43, 50, 53, 54; it did NOT re-split between splices: take 3 was
                       corrupted and redone by splice_chain42b.sh from scratchpad/L042/takes_v1/)
  splice_chain42b.sh   take 3 again, one splice at a time with a re-split before each (43, 50, 53, 54)
  medium_check42.py    Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; ids to merge)
  freeze42.sh          voice_hash.txt + the frozen script copies
  merge_vc.py, line_retest35.py, landcheck35.py, endcheck35.py, times42.py   generic helpers (L035-L041)
  sheet42.py, still42.py, hdsheet42.py, strips.py, frames.py   1080p sheets, one 1080p still, camera-move strips, frames from a video
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  names.txt, script_voiced.json, script_frozen.json, voice_hash.txt   the name test, the voiced / frozen script, md5s of the
                       frozen voice files
  insert_block42_s2.py a TEMPLATE for stage 2 (from L041's): STAGE1_MD5 = facts.py's md5 after stage 1
                       (b2a71f91f3f0ab5a50c795572decc122); write facts/stage2_block.py, then run it
Later stages: copy L041's insert_block41_s2.py pattern (insert_block42_sN.py with the previous stage's facts.py as the protected
base: its md5 is in STATE.md; markers "# >>> STAGE-N BLOCK BEGIN" / "# <<< STAGE-N BLOCK END" above the "later stages" line) and
heroes42.py (heroes42_sN.py for your lines, asserting the voice fields against script_voiced.json).

Stage 2 (1 Jan 2027 UTC; chapters II-III):
  insert_block42_s2.py facts/stage2_block.py -> facts.py between "# >>> STAGE-2 BLOCK BEGIN" / "# <<< STAGE-2 BLOCK END", above
                       the "later stages" line; asserts everything outside the block equals stage 1's facts.py (md5
                       b2a71f91f3f0ab5a50c795572decc122); re-running replaces the block in place
  facts/stage2_block.py  the STAGE-2 BLOCK (every on-screen string of II-III, computed and asserted; PAYOFF_OVERRIDE[2])
  heroes42_s2.py       hero / typed of lines 26-54 (typed built from facts.py); asserts id / text / spoken / gap_after of all 95
                       lines against script_voiced.json; then run make_beats.py (0 warnings)
  words42.py           every spoken word of lines A..B with its heard time (pick W() words; spot "two" inside "twenty-two")
                       python3 words42.py PROJECT A B
  tw42.py              text widths in world px with the film's fonts: python3 tw42.py 'TEXT|size|font' ...
Stage 3: copy insert_block42_s2.py as insert_block42_s3.py with STAGE-2's facts.py md5 (STATE.md) as the protected base and the
markers "# >>> STAGE-3 BLOCK BEGIN" / "# <<< STAGE-3 BLOCK END"; heroes42_s2.py as heroes42_s3.py for lines 55-79.

Stage 3 (1 Jan 2027 UTC; chapters IV-V):
  insert_block42_s3.py facts/stage3_block.py -> facts.py between "# >>> STAGE-3 BLOCK BEGIN" / "# <<< STAGE-3 BLOCK END", above
                       the "later stages" line; asserts everything outside the block (the STAGE-2 block included) equals stage 2's
                       facts.py (md5 1b722ab80abd88ccde8396a7f49f82e6); re-running replaces the block in place
  facts/stage3_block.py  the STAGE-3 BLOCK (every on-screen string of IV-V, computed and asserted; no PAYOFF override)
  heroes42_s3.py       hero / typed of lines 55-79 (typed built from facts.py; labels lit after a line listed under the next line);
                       asserts id / text / spoken / gap_after of all 95 lines against script_voiced.json; then run make_beats.py
Stage 4: copy insert_block42_s3.py as insert_block42_s4.py with STAGE-3's facts.py md5 (STATE.md) as the protected base and the
markers "# >>> STAGE-4 BLOCK BEGIN" / "# <<< STAGE-4 BLOCK END"; heroes42_s3.py as heroes42_s4.py for lines 80-95.

Stage 4 (1 Jan 2027 UTC; chapter VI, the finale, sound and score, the render, the upload files):
  insert_block42_s4.py facts/stage4_block.py -> facts.py (or argv[1], a scratch copy) between "# >>> STAGE-4 BLOCK BEGIN" /
                       "# <<< STAGE-4 BLOCK END"; asserts everything outside the block (the STAGE-2 / STAGE-3 blocks included)
                       equals stage 3's facts.py (md5 46b805789efdd6f29bbed718e555d4ed); writes atomically (tmp + rename)
  facts/stage4_block.py  the STAGE-4 BLOCK (every new on-screen string of VI and the finale; PAYOFF_OVERRIDE[6]; END_ROWS)
  heroes42_s4.py       hero / typed of lines 80-95; asserts the voice fields of all 95 lines; optional argv[1] = a film folder
  camcmp42.py, pixcmp42.py   camera and pixels of two builds before a cut (L039's; scratch paths set to scratchpad/L042/s4)
  review42.py          review sheets from the final render (24 frames, the stations, VI, the turns, the end window)
  mix_check35.py, word_mask35.py   Whisper medium.en on the final mix, line by line; per-word voice vs score + effects margin
The film folder holds stage 4's own scripts: render_final.py (the split render, cut at frame 11,335), make_sfx.py,
make_score.py, mix_final.py, burn_captions_end.py (see STATE.md "Done (stage 4)").
