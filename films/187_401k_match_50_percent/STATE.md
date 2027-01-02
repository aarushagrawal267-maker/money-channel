# 187_401k_match_50_percent: FINISHED (2 Jan 2027 UTC)

NEW topic (pillar money_math, currency USD). Airs Sat 23 Jan 2027 06:30 IST (Fri 22 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief187.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/187/
(source PDFs, text copies and page renders in src/). Not uploaded, not scheduled, not committed.

## Research (2 Jan 2027): see facts.py docstring
- Vanguard PDFs downloaded with curl (both opened): How America Saves 2026 (released June 16, 2026; data as of Dec 31,
  2025) and "Better match formulas for 401(k) plans" (July 2026). IRS "Retirement topics - Vesting" (last reviewed
  Apr 8, 2026).
- "Typical" -> "the most common" (HAS 2026: 50% on the first 6% of pay, 12% of plans with a match, 2025).
- 4.7% average / 4.0% median promised match (2025): confirmed. ~20% of $150,000+ earners not getting the full match:
  confirmed (Vanguard 2023 administrative data). Vesting: 49% of plans vest the match at once (so 51% wait), 22% use
  5- or 6-year graded schedules (2025); IRS: your own deferrals always 100% vested, graded up to 6 years.
- Dropped: 43% above the cap, 12.1% total savings rate (true but not needed), contribution limits (not mentioned).

## Progress
- [x] research, facts.py (asserts)
- [x] fonts: League Gothic (sign), Public Sans 800/700/600 (lab/labb/labs); fonts/LICENSES.txt
- [x] voice test of hard words (scratch 187/vt/: "four-oh-one-K", Vanguard, 4.7%, $60,000, $150,000): medium.en right
- [x] make_script.py -> script.json (121 words, 12 lines, 5 takes), beats lint 0 warnings
- [x] voice (Chatterbox): line 7 first read "don't collect it all" -> medium.en heard "collect AT all" (a meaning
      change) -> reworded "don't get the full match", T03 re-voiced with --only (line 6 came out identical), KEEP_TAKES
      build. small.en: 1.00 on 9 lines, line 2 0.92 ("401k" formatting), 11 0.82 ("plans" for "plan's"), 12 0.95
      ("and to know"; medium.en hears it right). medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 11 lines,
      line 2 0.92 (formatting). 36.88 s timeline. VOICE FROZEN. word_times.py -> audio/words.json
- [x] make_board.py textures, scene.py (THE LOCKER ROOM AFTER THE SHIFT); probes p1-p6 + strips of every move
      (scratch 187/p*.jpg): fixed the question cut at the top on line 3 (it steps aside and comes back for the loop),
      $3,600 cut at the top on line 5 (line 5 now holds the whole example, both blocks), the IRS notice cut at the top
      on line 9 and the checklist on line 12 (they leave as the camera moves), the D tag (bigger, fifth door bare and
      outlined), tiny padlocks (bigger), the empty frame before the ripple on line 4 (dashed layout outlines)
- [x] make_score.py (B-flat groove), final_steps.sh (music -2.5 dB); SOUND_ONLY: mix -14.9 LUFS, noise_scan 0/147
- [x] make_meta.py -> meta.json + credits.md (title 58 chars, description 2.3 KB, 6 localisations <= 60)
- [x] final #1 (36.87 s, 1106 frames): 25 frames reviewed (scratch 187/fin1_a.jpg, fin1_b.jpg) + full-res crops
      (crop1.jpg). noise_scan 0/147; loop seam 2.06/255. Found: the burned caption chunk "5 WORKERS EARNING $150,000"
      (4-word chunks split "1 in 5") -> caption text "1-in-5" (script.json text + timing.json caption by hand; audio
      untouched; word_times.py re-run so words.json stays newer); line 4's 1.4 s of empty doors before the ripple -> the
      36 doors now fill from "and"; the red tag's text overflowing (tag wider); headings in dim light (pools lifted)
- [x] final #2 (36.87 s, 1080x1920): 23 frames (scratch 187/fin2_a.jpg, fin2_b.jpg): clean; "$600 OF MATCH LEFT" now
      lands on "below" (+0.12 s) so it holds 1.1 s before the glide home. noise_scan 0/147 (final_captions.mp4 = output
      mp4); loop seam 2.07/255 (grain); mix -14.9 LUFS, peak -2.0 dBFS, music stem -31.0 LUFS. Near-empty scan
      (scratch 187/tools/scan.py) flags 27.1-29.6 s only because its brightness test misses the dim bank labels: the
      frames there show the 100-locker bank and its labels (checked by eye).
- [x] thumbnail: thumb_t 0.6, thumb_cut 1.0 (frame 0: question + 50% + its line, sharp); 810x1440, 1.45 MB
- [x] film_spec.py -> pipeline/specs/187_401k_match_50_percent.json, output/187_401k_match_50_percent.mp4 (61.6 MB, =
      the captioned final), output/187_401k_match_50_percent_thumb.png; photos.json (no photos, no recreations)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4
      kept

- [x] coordinator review (2 Jan 2027): two on-screen echoes of the narration fixed, voice untouched: the red tag
      "NOT THE / FULL MATCH" -> "SOME MATCH / UNCLAIMED" (same 165 size, same timing; tag widened to 1340 and tied
      23 px further right, the key line 60 higher so they stay clear), "51% MAKE YOU WAIT" -> "51% VEST LATER" (sign
      size unchanged, 400). final #3: noise_scan 0/147, loop seam 2.04/255; frames at 23.9 s and 29.5 s checked;
      output mp4 replaced (61.3 MB); thumbnail frame unchanged (kept, identical); intermediates deleted.
      Second round (coordinator): D_SUB2 -> "DON'T SAVE ENOUGH / TO CLAIM IT ALL", D_SUB the same, D_OK -> "= CLAIMS IT
      ALL" (sizes 340 / 230 unchanged). final #4: noise_scan 0/147, loop seam 2.04/255; 24.0 s frame: fits, clear of
      the tag; a 3-word-run check of every line (typed rows joined) finds line 7 clean; lines 3, 4 and 6 share runs
      only through their figure labels (CAP: 6% OF PAY, YOU PUT IN 6%, 4.7%). Output mp4 replaced; thumbnail kept.

To rebuild sound + film: films/187_401k_match_50_percent/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 0.6 1.0 and tools/film_spec.py. audio/medium_check.py is a copy of 123's. No shared tool was
changed. Commit audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives (not done: the brief says
no commits).

## Look: THE LOCKER ROOM AFTER THE SHIFT
A workplace locker room after the last shift, seen straight on: a towering wall of steel box lockers in petrol-blue
enamel (louvres, brass card frames, latches, scuffs), warm pools from caged bulkhead lamps over each cluster and cool
dark between. Big words are sign-painted across the doors in cream enamel (the door seams run through the letters);
the employer's match is painted in safety yellow; small print is on white paper notices held by round magnets;
padlocks are vesting. TRUE SCALE: one door = $100: you put in 36 doors ($3,600), the match is 18 yellow doors
($1,800), exactly half.
