Durable copy of the L043_sip_explained stage helper scripts (from scratchpad/L043/tools and scratchpad/L043/facts).
Paths inside point at /tmp/claude-0/s/304593061043/scratchpad/L043/; if the scratchpad is gone, copy this folder back there
(*.py / *.sh -> scratchpad/L043/tools, facts/ -> scratchpad/L043/facts, names.txt / script_voiced.json / script_frozen.json /
voice_hash.txt -> scratchpad/L043/). Most are adapted from tools/long_film/L042/ (same usage; "42" -> "43" in the names).

Stage 1 (1 Jan 2027 UTC):
  make_script43.py     wrote script.json's text / spoken / gap_after (do NOT re-run: the voice is frozen); prints words per take
                       and per stage; flags digits and banned words (today, now, currently, this year, this month, XIRR, we, our,
                       dollars) in spoken. SIP_SP / NAV_SP = the spellings chosen by the pronunciation test ("S-I-P", "N-A-V").
  heroes43.py          hero / typed of every line (1-24 built, 25-96 PLAN) and the fact_notes; asserts id / text / spoken / gap
                       unchanged against script_voiced.json; then run make_beats.py (0 warnings)
  assemble_facts43.py  built facts.py = header + research docstring + MODEL BLOCK (research lines 215-1063, verbatim) +
                       facts/film_block.py (do NOT re-run once a later stage appends a block to facts.py)
  make_meta43.py       writes meta.json (title, description, tags, localizations, sources, chapters, end screen) and measures
                       the description as pipeline/upload.py builds it (re-run after any timing change; keeps lead / tail /
                       thumb_t)
  set_tail43.py        sets meta.json tail so the end screen is the last 16 s from L(95) - 0.4 (finale lines 94-96)
  make_est43.py        a scratch copy with an ESTIMATED timing (probe it with L043_PROJECT=scratchpad/L043/est)
  name_test43.py       the pronunciation test (names.txt; tts-venv python; Whisper small.en + medium.en with word times)
  chatterbox43.py      a copy of tools/chatterbox_film.py whose norm() reads "S-I-P" / "S-I-Ps" / "N-A-V" as the acronyms
                       Whisper writes. Run: nohup setsid /home/user/tts-venv/bin/python chatterbox43.py films/L043_sip_explained
                       > films/L043_sip_explained/audio/chatterbox.log 2>&1 &   then KEEP_TAKES=1 tools/film_build.sh ... voice
  medium_check43.py    Whisper medium.en, beam 5, on line clips (audio/voice_check_medium.json; ids to merge); letter spellings
  splice43.py          re-voice ONE line and splice it into its take (tts-venv python; ALWAYS REQUIRE=<word>), then
                       KEEP_TAKES=1 voice + word_times.py. Re-split (split_takes.py) between two splices in the SAME take.
  freeze43.sh          voice_hash.txt + the frozen script copies
  checks43.py + checks_lib.py   layout checks at every hold (EDGE 5 % / 7 %, LOW under 74 %, SMALL under 20 px caps at 1080p
                       with L043's cap heights: Yantramanav 0.625, Kadwa 0.705, Vesper Libre 0.676, Dekko 0.556; OVER overlaps):
                       python3 checks43.py PROJECT T0 T1 [step]
  rule443.py           show a phrase one way: texts on screen repeating 3+ consecutive spoken words of the line (RecCard quotes
                       are reported as "QUOTE (RECREATION, accepted)")
  words43.py           every spoken word of lines A..B with its heard time (pick W() words; spot "two" inside "twenty-two")
  tw43.py              text widths in world px with the film's fonts: python3 tw43.py 'TEXT|size|font' ...
  still43.py, sheet43.py, strips.py, frames.py, landcheck35.py, endcheck35.py, merge_vc.py, line_retest35.py, times43.py,
  chtable43.py         1080p stills and sheets, camera-move strips, frames from a video, landing crops, the end-screen check,
                       voice-check merging, the chapter table for STATE.md
  insert_block43_s2.py a TEMPLATE for stage 2 (from L042's): set STAGE1_MD5 to facts.py's md5 after stage 1 (STATE.md), write
                       facts/stage2_block.py, then run it (markers "# >>> STAGE-2 BLOCK BEGIN" / "# <<< STAGE-2 BLOCK END" above
                       the "later stages" line)
  facts/header.txt, facts/film_block.py   the sources of facts.py's header and FILM BLOCK
  names.txt, script_voiced.json, script_frozen.json, voice_hash.txt   the name test, the voiced / frozen script, md5s of the
                       frozen voice files

Stage 2 (1 Jan 2027 UTC):
  insert_block43_s2.py STAGE1_MD5 = f13bb4c793823b2672b11ab9b9b5129d; puts facts/stage2_block.py between "# >>> STAGE-2 BLOCK BEGIN"
                       / "# <<< STAGE-2 BLOCK END" above the "later stages" line (re-running replaces it). facts.py md5 after stage 2:
                       f956ce2e3c23d9861b8bfa6b5c6c2164 (stage 3's protected base: copy this script as insert_block43_s3.py)
  facts/stage2_block.py  the STAGE-2 BLOCK (every on-screen string of chapters II-III, LUMP_LIST, asserts)
  heroes43_s2.py       hero / typed of lines 25-53 (asserts id / text / spoken / gap_after against script_voiced.json); then
                       make_beats.py
  hdsheet43.py         1080p frames (downsized to 960x540) on one sheet: python3 hdsheet43.py PROJECT OUT.jpg t1,t2,... [cols]

Stage 3 (1 Jan 2027 UTC):
  insert_block43_s3.py BASE_MD5 = f956ce2e3c23d9861b8bfa6b5c6c2164 (stage 2's facts.py); puts facts/stage3_block.py between
                       "# >>> STAGE-3 BLOCK BEGIN" / "# <<< STAGE-3 BLOCK END" above the "later stages" line (re-running replaces it;
                       it strips only its own block). facts.py md5 after stage 3: see STATE.md "What stage 4 must know (from stage 3)"
                       (stage 4's protected base: copy this script as insert_block43_s4.py)
  facts/stage3_block.py  the STAGE-3 BLOCK (every on-screen string of chapters IV-V, S4D_W119, the BER ramp, asserts)
  heroes43_s3.py       hero / typed of lines 54-77 (asserts id / text / spoken / gap_after against script_voiced.json); then
                       make_beats.py
  pixcmp43.py          chapters I-III pixel check: python3 pixcmp43.py REF_PROJECT NEW_PROJECT t1,t2,...  (REF = a scratch copy of
                       the film with the previous items.py and ch01-03 only, symlinked audio / fonts / assets / script.json / meta.json /
                       photos.json, and a _kit symlink beside its folder); prints the max pixel difference per time

Stage 4 (1 Jan 2027 UTC):
  insert_block43_s4.py BASE_MD5 = 796fa0fe558768346d32253505a72fe7 (stage 3's facts.py); puts facts/stage4_block.py between
                       "# >>> STAGE-4 BLOCK BEGIN" / "# <<< STAGE-4 BLOCK END" above the "later stages" line (re-running replaces it;
                       it strips only its own block; an optional argument names another facts.py, e.g. a scratch copy)
  facts/stage4_block.py  the STAGE-4 BLOCK (every on-screen string of chapter VI and the finale, PAYOFF_OVERRIDE[6], asserts)
  heroes43_s4.py       hero / typed of lines 78-96 (asserts id / text / spoken / gap_after against script_voiced.json; an optional
                       argument names the film folder); then make_beats.py
  camcmp43.py          camera + focus identical before a cut: python3 camcmp43.py PROJECT_A PROJECT_B CUT_FRAME (L042's camcmp42)
  word_mask35.py       per-word masking check of the mix stems: python3 word_mask35.py PROJECT [music|sfx|both]
  mix_check35.py       Whisper medium.en (beam 5, soundfile -> numpy) on the final mix, line by line: python3 mix_check35.py PROJECT OUT.json
  make_meta43.py       (updated) the merged chapter "What an SIP is: units, NAV, 3 pm cut-off", VI's and the finale's chapter titles,
                       the description's VI note and dated tax / caps / study wording; asserts every chapter >= 11 s and no
                       "now / today / current / this year" in the description
  The film folder also holds this stage's render_final.py, make_score.py, make_sfx.py, mix_final.py and burn_captions_end.py.
  clear43.py           (review) clearance between separate groups, what checks43's OVER misses: text vs text (different anchors;
                       24 px side by side / diagonal, 12 px stacked, 8 px on one baseline), text vs bars / bins (12 px), text vs long
                       solid chart lines: python3 clear43.py PROJECT T0 T1 [step] [px]
  rechunk43.py         (review) re-render named chunks of out/final_chunks.json and splice them losslessly into out/final.mp4 (the
                       kept pieces are cut from the old final.mp4 at the chunk boundaries): python3 rechunk43.py PROJECT c026,c030 [workers]
