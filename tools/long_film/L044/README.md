Durable copy of the L044_nirma stage helper scripts (from scratchpad/L044/tools and scratchpad/L044/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L044/; if the scratchpad is gone, copy this folder back there
(*.py / *.sh -> scratchpad/L044/tools, facts/ -> scratchpad/L044/facts, names.txt / script_voiced.json / script_frozen.json /
voice_hash.txt -> scratchpad/L044/). Most are adapted from tools/long_film/L043/ (same usage; "43" -> "44" in the names).

Stage 1 (1 Jan 2027 UTC):
  make_script44.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen); prints words per take
                       and per stage; flags digits and banned words (today, now, currently, this year, latest, we, our, legend,
                       visionary, rags, self-made, took on, daughter, Dr) in spoken. KB_SP = "Kursunbhai", LAB_SP = "L-A-B" (the
                       pronunciation test's choices).
  heroes44.py          hero / typed of every line (1-22 built, 23-94 PLAN) and the fact_notes; asserts id / text / spoken / gap
                       unchanged against script_voiced.json; then run make_beats.py (0 warnings)
  assemble_facts44.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 272-814, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta44.py       writes meta.json (title, description, tags, localizations, sources, chapters, end screen) and measures
                       the description as pipeline/upload.py builds it (re-run after any timing change; keeps lead / tail /
                       thumb_t); asserts no undated word and no share talk in the description, chapters >= 11 s
  set_tail44.py        sets meta.json tail so the end screen is the last 16 s from L(92) - 0.4 (finale lines 92-94)
  make_est44.py        a scratch copy with an ESTIMATED timing (probe it with L044_PROJECT=scratchpad/L044/est)
  name_test44.py       the pronunciation test (names.txt; tts-venv python; Whisper small.en + medium.en with word times)
  chatterbox44.py      a copy of tools/chatterbox_film.py whose norm() reads "L-A-B" as the acronym Whisper writes. Run:
                       nohup setsid /home/user/tts-venv/bin/python chatterbox44.py films/L044_nirma > films/L044_nirma/audio/
                       chatterbox.log 2>&1 &   then KEEP_TAKES=1 tools/film_build.sh films/L044_nirma voice
  medium_check44.py    Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; ids to merge)
  splice44.py          re-voice ONE line and splice it into its take (tts-venv python; ALWAYS REQUIRE=<word>, alternatives
                       "a|b"; CHOOSE=medium prefers medium's score), then KEEP_TAKES=1 voice + word_times.py. Re-split
                       (split_takes.py) between two splices in the SAME take.
  splice_chain44.sh    stage 1's chain: lines 26, 60, 75, 79 (one per take), then the re-split and word times (line 2 was spliced
                       first on its own with REQUIRE="half|3.5" CHOOSE=medium)
  freeze44.sh          voice_hash.txt + the frozen script copies
  checks44.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at 1080p
                       with L044's cap heights: Jaldi 0.607, Cambay 0.688, Sahitya 0.637, Biryani 0.758; OVER overlaps):
                       python3 checks44.py PROJECT T0 T1 [step]
  clear44.py           clearance between separate groups (L043's clear43 with Trough counted as a bar): text vs text (24 px side
                       by side / diagonal, 12 px stacked, 8 px on one baseline), text vs bars / troughs (12 px), text vs long
                       solid chart lines (axes): python3 clear44.py PROJECT T0 T1 [step] [px]
  rule444.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line (RecCard quotes
                       are reported as "QUOTE (RECREATION, accepted)")
  words44.py           every spoken word of lines A..B with its heard time (pick W() words; spot "two" inside "twenty-two")
  tw44.py              text widths in world px with the film's fonts: python3 tw44.py 'TEXT|size|font' ...
  still44.py, hdsheet44.py, strips.py, frames.py, chtable44.py   1080p stills and sheets, camera-move strips, frames from a
                       video, the chapter table for STATE.md
  insert_block44_s2.py a TEMPLATE for stage 2 (from L043's): set STAGE1_MD5 to facts.py's md5 after stage 1 (STATE.md), write
                       facts/stage2_block.py, then run it (markers "# >>> STAGE-2 BLOCK BEGIN" / "# <<< STAGE-2 BLOCK END" above
                       the "later stages" line)
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  names.txt, names_test.log, script_voiced.json, script_frozen.json, voice_hash.txt   the name test, the voiced / frozen
                       script, md5s of the frozen voice files
L043's other helpers (line_retest35.py, merge_vc.py, landcheck35.py, endcheck35.py, pixcmp43.py, camcmp43.py, rechunk43.py,
desc_measure43.py, word_mask35.py, mix_check35.py) are in tools/long_film/L043/: adapt "43" -> "44" and the paths before use.

Stage 2 (1 Jan 2027 UTC, chapters II-III):
  facts/stage2_block.py  the STAGE-2 BLOCK of facts.py (every on-screen string of II-III, asserted; U3's PAYOFF_OVERRIDE);
                       insert with insert_block44_s2.py (STAGE1_MD5 = 0b9488d335009fe872d51f2bd96fbdd3; re-running replaces the block)
  heroes44_s2.py       hero / typed of lines 23-47 from facts.py (asserts the voice fields of all 94 lines against
                       script_voiced.json); then make_beats.py (0 warnings)
  pixdump44.py + pixcmp44.py   dump 1080p frames of a build as .npy / compare two dumps (chapter I pixel-identical check:
                       a scratch copy with stage 1's facts.py, items.py, scene.py, ch01.py, a _kit symlink beside it)
  insert_block44_s3.py a TEMPLATE for stage 3 (protected base = facts.py md5 after stage 2; markers STAGE-3 BLOCK)

Stage 3 (1 Jan 2027 UTC, chapters IV-V):
  facts/stage3_block.py  the STAGE-3 BLOCK of facts.py (every on-screen string of IV-V, asserted; U5's PAYOFF_OVERRIDE); insert
                       with insert_block44_s3.py (STAGE2_MD5 = 6f2cd8112f09c491118b399e4c12f729; re-running replaces the block)
  heroes44_s3.py       hero / typed of lines 48-75 from facts.py (asserts the voice fields of all 94 lines against
                       script_voiced.json); then make_beats.py (0 warnings)
  map44.py             builds films/L044_nirma/maps44.json (coastlines for IV's Gujarat insets and V's route map) from Natural
                       Earth 1:50m LAND polygons (public domain) via world-atlas@2 land-50m.json (ISC; download it once with
                       curl -s -o land-50m.json https://cdn.jsdelivr.net/npm/world-atlas@2/land-50m.json); land only, no borders;
                       places approximate (Trona: the Commons photo's GPS); the route map drops islands under 1.5 degrees
  hdframes44.py        full 1920x1080 frames as JPEGs from one build (1080p close-ups): python3 hdframes44.py PROJECT OUTDIR t1,t2
  clear44.py           (changed in stage 3) also counts items.PanGrid (its box) and items.CementBags (the rows of bags) as bars
  insert_block44_s4.py a TEMPLATE for stage 4 (STAGE3_MD5 = facts.py's md5 after stage 3, markers STAGE-4 BLOCK, reads
                       facts/stage4_block.py)

Stage 4 (1 Jan 2027 UTC, chapter VI, the finale, continuity, sound, render, upload files):
  facts/stage4_block.py  the STAGE-4 BLOCK of facts.py (every on-screen string of VI and the finale, asserted; U6's
                       PAYOFF_OVERRIDE; RECREATION lines R12-R14 by _q2); insert with insert_block44_s4.py (STAGE3_MD5 =
                       4612a10a4470b556ac3fb92d0063c58c; re-running replaces the block)
  heroes44_s4.py       hero / typed of lines 76-94 from facts.py (asserts the voice fields of all 94 lines against
                       script_voiced.json); then make_beats.py (0 warnings)
  ucheck44.py          is each U board off frame while its payoff is painted, and when is it whole in frame? (PROJECT)
  camdump44.py         the camera + light of every frame f0..f1 of one build as .npy (frames rendered before a chapter was built
                       stay valid if two dumps match: stage 4 compared frames 0-10,623: max difference 0)
  cuekinds44.py        which item classes cue which sounds, and how often (to write finale.py's VOICE table)
  seeksheet44.py       seek-based frames (-ss before -i) from a long render on one sheet; KEEP=1 keeps the full frames
  word_mask44.py, mix_check44.py, endcheck44.py, rechunk44.py   L043's word_mask35 / mix_check35 / endcheck35 / rechunk43
                       (same usage): per-word voice vs score + effects in 1-4 kHz; Whisper medium.en on the final mix line by
                       line; the end screen's right 40 %; re-render named chunks and splice them into out/final.mp4
  desc_measure44.py    the description as pipeline/upload.py build_body builds it with the chapters (run from pipeline/)
  make_meta44.py       (changed in stage 4) the chapter at line 79 retitled ("US write-down, phosphates and a withdrawn demerger"),
                       line 76's "What cheap costs: cheaper rivals"; the description dated for the air date (the US business
                       named with its FY2025-26 turnover and loss, the demerger proposed / withdrawn, IISc general, the
                       recreations / maps / sound note); the thumbnail note (stage 4 chose 1A at 14.3 s)
  In the film folder (stage 4): render_final.py (31 fixed chunks, a cut at frame 10,624), make_sfx.py, make_score.py,
  mix_final.py, burn_captions_end.py (L043's methods, this film's sounds, score and end-screen centre 29.5 %).
  (review fix, 1 Jan 2027) facts/stage4_block.py: S7_REAL is a pair ("1969'S KILO ≈ 2× THIS", "IN REAL TERMS · COMPUTED"), asserted
                       with the ratio's direction; heroes44_s4.py joins both rows into line 92's typed; finale.py draws them as two
                       rows (the heaps, sheet, works and closing rows 20 px lower); c029-c030 re-rendered with rechunk44.py
