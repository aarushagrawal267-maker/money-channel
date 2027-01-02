Durable copy of the L045_car_true_cost stage helper scripts (from scratchpad/L045/tools and scratchpad/L045/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L045/; if the scratchpad is gone, copy this folder back there
(*.py / *.sh -> scratchpad/L045/tools, facts/ -> scratchpad/L045/facts, names.txt / names_test.log / script_voiced.json /
script_frozen.json / voice_hash.txt -> scratchpad/L045/). Most are adapted from tools/long_film/L044/ (same usage; "44" -> "45").

Stage 1 (2 Jan 2027 UTC):
  make_script45.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen); prints words per take
                       and per stage; flags digits and banned words (today, now, currently, this year, latest, right now, we, our,
                       should, must, buy used, don't lease, refinance, pre-approved, waste) in spoken; asserts the chronology lint
                       (after take 1 only 2025, 2025). ISC = "Eye-See-Cars" (the name test's choice for iSeeCars).
  heroes45.py          hero / typed of every line (1-23 built, 24-92 PLAN) and the fact_notes; asserts id / text / spoken / gap
                       unchanged against script_voiced.json; then run make_beats.py (0 warnings)
  assemble_facts45.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 214-897, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta45.py       writes meta.json (title, description, tags, localizations, sources, chapters, end screen) and measures the
                       description as pipeline/upload.py builds it (re-run after any timing change; keeps lead / tail / thumb_t);
                       asserts no undated word, no advice words, "two different measures" and the US / education line, chapters >= 11 s
  set_tail45.py        sets meta.json tail so the end screen is the last 16 s from L(90) - 0.4 (finale lines 90-92)
  make_est45.py        a scratch copy with an ESTIMATED timing (2.75 words a second; probe it with L045_PROJECT=scratchpad/L045/est)
  name_test45.py       the pronunciation test (names.txt; tts-venv python; Whisper small.en + medium.en with word times)
  chatterbox45.py      a copy of tools/chatterbox_film.py whose norm() maps Triple A -> AAA, Eye-See-Cars -> iSeeCars, "slash",
                       U.S. -> US (so correct readings are not mismatches). Run: nohup setsid /home/user/tts-venv/bin/python
                       chatterbox45.py films/L045_car_true_cost > films/L045_car_true_cost/audio/chatterbox.log 2>&1 &
                       then KEEP_TAKES=1 tools/film_build.sh films/L045_car_true_cost voice
  splice45.py          re-voice ONE line and splice it into its take (tts-venv python; REQUIRE=<word>), then KEEP_TAKES=1 voice +
                       word_times.py (same norm mapping)
  medium_check45.py    Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; same norm mapping)
  freeze45.sh          voice_hash.txt + the frozen script copies
  checks45.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at 1080p with
                       the L045 cap heights: Hanken 0.697, Mansalva 0.702, Staatliches 0.696, Stick No Bills 0.700, Sometype 0.650,
                       Old Standard 0.712; OVER overlaps): python3 checks45.py PROJECT T0 T1 [step]
  clear45.py           clearance between separate groups (L044's clear44 with items.Tape (its unrolled length), the TapeMeasure
                       blade + tail and case, and CarTop counted as bars): python3 clear45.py PROJECT T0 T1 [step] [px]
  rule445.py           show a phrase one way (RecCard quotes reported as accepted)
  words45.py, tw45.py, still45.py, hdsheet45.py, strips.py, frames.py, chtable45.py   word times, text widths, 1080p stills and
                       sheets, camera-move strips,
                       frames from a video, the chapter table for STATE.md
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  names.txt, names_test.log, script_voiced.json, script_frozen.json, voice_hash.txt   the name test, the voiced / frozen script,
                       md5s of the frozen voice files
L044's other helpers (insert_block44_s2.py, pixdump44.py / pixcmp44.py, hdsheet44.py, ucheck44.py, camdump44.py, ...) are in
tools/long_film/L044/: adapt "44" -> "45" and the paths before use (insert_block45_s2.py here is READY: STAGE1_MD5 = 50d86aaf75aa1d96bfeb4790f894951e, markers "# >>> STAGE-2 BLOCK BEGIN", reads facts/stage2_block.py).

Stage 2 (2 Jan 2027 UTC; chapters II-III):
  facts/stage2_block.py   the STAGE-2 BLOCK of facts.py (inserted by insert_block45_s2.py; every on-screen string of II-III, asserted)
  heroes45_s2.py       hero / typed of lines 24-47 as ch02.py / ch03.py build them (asserts the voice fields against
                       script_voiced.json); then run make_beats.py (0 warnings)
  pixdump45.py / pixcmp45.py   the chapter I pixel-identical check: pixdump45.py PROJECT OUTDIR t1,t2,... (1920x1080 .npy) on a
                       stage-1 copy (scratchpad/L045/pix_base: git show c1a1547 facts.py + the stage-1 items.py / scene.py /
                       ch01.py, audio / fonts / assets linked, scratchpad/L045/_kit -> films/_kit) and on the film; pixcmp45.py A B
  insert_block45_s3.py READY for stage 3: STAGE2_MD5 = 9cd9bc5cca33e28ab22c9ffac96d329a (facts.py after stage 2, incl. the review fix), markers
                       "# >>> STAGE-3 BLOCK BEGIN (insert_block45_s3.py)" / "# <<< STAGE-3 BLOCK END", reads facts/stage3_block.py
                       (optional args FACTS BLOCK for a dry test; dry-tested on a copy, idempotent)

Stage 3 (2 Jan 2027 UTC; chapters IV-V):
  facts/stage3_block.py   the STAGE-3 BLOCK of facts.py (inserted by insert_block45_s3.py; every on-screen string of IV-V, asserted)
  heroes45_s3.py       hero / typed of lines 48-71 as ch04.py / ch05.py build them (asserts the voice fields against
                       script_voiced.json); then run make_beats.py (0 warnings)
  landings45_s3.py     the landing moments of IV or V (before / after each figure's word) for frames.py, relative to a draft's
                       start: python3 landings45_s3.py PROJECT 4|5 T0  -> two lines (times, labels)
  clear45.py           CHANGED: TileGrid, SteelRule, StackTape and DashBlock (stage 3's items) count as bars
  insert_block45_s4.py READY for stage 4: STAGE3_MD5 = 5df1a2b7327bcb21f7be824b7c1f3809 (facts.py after stage 3), markers
                       "# >>> STAGE-4 BLOCK BEGIN (insert_block45_s4.py)" / "# <<< STAGE-4 BLOCK END", reads facts/stage4_block.py
                       (optional args FACTS BLOCK for a dry test; dry-tested on a copy, idempotent)
  (the chapter I-III pixel check of stage 3 used pixdump45.py / pixcmp45.py on the film itself: frames dumped BEFORE any stage-3
  change, again after, compared; scratchpad/L045/s3/pix_before, pix_after)
