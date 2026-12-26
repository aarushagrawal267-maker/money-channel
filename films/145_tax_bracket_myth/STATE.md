# 145_tax_bracket_myth: FINISHED (26 Dec 2026)

NEW topic (pillar money_math, currency USD). Airs Fri 8 Jan 2027 18:30 IST (Fri 8 Jan, 8:00 am ET).
Title (working title kept): "Can a Raise Push You Into a Higher Tax Bracket? The Math" (56 chars).
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
Scheduling note from the research: keep 14+ days from tax_refund_3366.

## Research (26 Dec 2026; pages in scratch 145/dl, curl HTTP 200)
- IRS IR-2025-103 (Oct 9, 2025) CONFIRMED: single 10% <= $12,400; 12% over $12,400; 22% over $50,400; 24% over
  $105,700; standard deduction $16,100; "generally apply to tax returns filed in 2027".
- Rev. Proc. 2025-32 Table 3 (primary PDF) CONFIRMED: $1,240 + 12% over $12,400; $5,800 + 22% over $50,400 (to $105,700).
- Tax on $55,000 = $6,812 (12.385% -> 12.4%) re-done and asserted in facts.py. Rate-schedule figures; the IRS Tax Table
  ($50 rows, under $100k) can differ by a few dollars: said in the description.
- Lead wording changed: "can't shrink your take-home through income tax" -> "moving up a bracket can't shrink your
  take-home pay" (some income-tax credits have cliffs); on screen "BRACKETS ONLY: CREDIT AND BENEFIT CLIFFS ARE A
  SEPARATE ISSUE".

## Progress
- [x] facts.py (asserts), script.json (scratch 145/make_script.py), beats lint 0 warnings
- [x] pronunciation test (scratch 145/vtest, medium.en beam 5): all numbers right; "bracket" after "percent" once heard
      "racket" (the build's retries handle it; the built line is heard right)
- [x] voice (Chatterbox, first build, 41.95 s, speech 36.3 s): small.en 1.00 on all 13 lines; medium.en beam 5
      (audio/medium_check.py -> voice_check_medium.json) 1.00 on all 13, numbers heard as the right digits; split 0
      flagged; words.json written. FROZEN.
- [x] fonts/ + LICENSES.txt (Cabin Sketch Bold, Kalam Bold, Patrick Hand, Barlow Condensed SemiBold; cond/hand)
- [x] make_board.py (concrete, slate, oak, chalk), scene.py, probes (every line, 3 rounds), strips (rule, axes->bands,
      levelling, wide + return), edge/overlap/glyph check (scratch 145/tools/check.py) 0 issues
- [x] make_score.py, final_steps.sh (music 0 dB after final #1), meta.json + credits.md (scratch 145/make_meta.py)
- [x] final #1 (1258 frames, render 525 s + captions 84 s): 28 frames (fin1 sheets), full-res crops: fixes: line 3 board
      empty 1.7 s (axes + header earlier), line 11/12 boards empty ~1 s (labels earlier), "LAST $4,600" arrow struck the
      L, double smudge at the loop, music stem -33.5 LUFS -> music 0 dB, band darker under the fixed lines.
- [x] final #2: 32 frames: fixes: chart header fades before the camera leaves it (was cut at the top mid-move), the
      $50,400 dashed line now draws before the 22% arrow rises from it.
- [x] final #3 (1258 frames, 41.93 s, 1080x1920; render 511 s + captions 84 s): 32 frames (scratch 145/fin3/sheet0-2.png),
      full-res crops: clean; every number re-read against facts.py (list of every on-screen string with digits checked);
      edge/overlap/glyph check 0 issues; near-empty scan longest run 0.90 s (the B->C whip); loop seam full-res mean
      2.8/255, worst 32 px block 4.0 (grain only). Mix -15.0 LUFS, peak -1.5 dBTP; ducked music stem -31.5 LUFS; whole
      mix (medium.en beam 5, scratch 145/tools/mixcheck.py) word for word apart from number formatting.
- [x] on-screen literals "22% BRACKET(:)" pinned to F.R3_TXT after the render (identical strings, film unchanged)
- [x] film_spec.py -> pipeline/specs/145_tax_bracket_myth.json, output/145_tax_bracket_myth.mp4 (87 MB, = the captioned
      final), output/145_tax_bracket_myth_thumb.png (1.40 MB, 810x1440; thumb_t 2.3 = the hook at rest after 12.4% lands,
      thumb_cut 0.66: hook re-centred, soft seams; 0.62 cut the 12.4%, 0.70 showed half a source line)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

## Script (13 lines, 124 spoken words, one take per line)
1 22% bracket. 12.4% tax. / 2 A higher bracket only taxes the dollars above the line. / 3 Here's the math: 2026 federal
brackets, single filer. / 4 The first $12,400 of taxable income: 10%. / 5 Up to $50,400: 12%. / 6 Only the part above
that line pays 22%. / 7 At $55,000, that's just the last $4,600. / 8 Total income tax: $6,812. / 9 An average of 12.4%. /
10 Each extra $100 above the line costs $22. / 11 So moving up a bracket can't shrink your take-home pay. / 12 Use your
marginal rate for decisions, your average rate for budgeting. / 13 Next time a raise pushes you up a bracket, remember:
(loops into 1)

## Look: THE LECTURE THEATRE AFTER CLASS
The front wall of a university lecture theatre at night: a triple-tier sliding chalkboard of green-black slate in a
honey-oak frame on board-formed concrete, aluminium chalk trays (white/yellow/pink sticks, felt erasers), oak rails, a
projector-screen case, a wall clock whose second hand steps in a loop-safe rhythm, a wooden ruler / protractor / compass /
set square on the concrete, downlight pools. Everything is chalk: white working, pink = the 22% dollars above the line,
yellow = the answer 12.4%; erased marks leave soft smudges. TRUE SCALE: the chart runs income UP (1 px = $20) and the
rate ACROSS (1 point = 75 px), so each band's AREA is its tax; the bands level out into one flat 12.4% block of the same
area; the raise is 100 chalk squares (1 square = $1), 22 shaded pink.

## Layout (scene.py)
Columns XL/XR = -2300/+2300, slate tops TY = 0 / 6300 / 12600 (slates 5700 tall, then tray + rail). A hook (XL,0) ->
B rule (XL,6300) -> C the math (XL,12600; lines 3-9; header away during chart close-ups) -> whip -> D raise (XR,12600) ->
E take-home (XR,6300) -> F lesson (XR,0) -> wide over the whole wall -> A = the frame-0 key (last 0.6 s held frame by
frame, wobble cancelled). 12.4% is chalked over "?" on 'twelve' (line 1) and wiped back to "?" on 'remember' (line 13).

To rebuild sound + film: films/145_tax_bracket_myth/final_steps.sh, then tools/film_spec.py. No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/145/ (make_script.py, make_meta.py, tools/check.py, tools/sheet.py)
