# 116_side_hustle_tax: state (resume from here)

Remake of 074_side_hustle_tax ("How Much Tax Do You Pay on a Side Hustle? (US)"). Pillar earn_more, USD, US viewer.
Airs Tue 29 Dec 2026 22:30 IST (noon ET). No new research: facts.py copies the old spec's constants, source comments
and asserts; every on-screen string is pinned there.

## Look: THE BAKER'S BENCH AT NIGHT
A home baker's maple bench under one warm pendant lamp (make_board.py: long-grain maple butcher-block strips, flour
dusting, knife marks). The profit is a PIE: a cherry lattice pie in its tin = the $10,000 example profit; the slices
that belong to others are cut out of it TO SCALE (SE tax 50.9°, income tax 32.1°, a quarter 90°, the 22% bracket
109.8°). Lettering is COCOA dusted through a stencil (Bricolage Grotesque condensed; numbers in Fraunces Black soft),
raspberry powder for tax figures; kraft tags on baker's twine; a recipe card (Courier Prime) for the method; a drawing
of the top of Schedule SE (Libre Franklin); white bakery boxes tied with twine for the four estimated payments.
Not used before: no bench / pie / bakery world in any film.

## Script (12 lines, 122 spoken words, one line per take, 44.9 s) -- see script.json
1 $10,000 of side profit can mean about $2,300 in tax. / 2 First: self-employment tax, 15.3%. / 3 12.4% Social
Security, 2.9% Medicare. / 4 It's charged on 92.35% of profit. / 5 On $10,000, about $1,400. / 6 Then income tax: in
the 12% bracket, roughly $900 more. / 7 Together: about 23% of your profit. / 8 22% bracket? About 30%. Plus any state
tax. / 9 Net earnings of $400 or more? You file Schedule SE. / 10 Expect to owe $1,000 or more? Pay estimated tax, four
times a year. / 11 The last one for 2026: January 15, 2027. / 12 Not tax advice. Set aside a quarter or more of each
payment, because... (loops into 1)

## Progress
- [x] facts.py (old asserts + checks of every string shown), script.json (+ fact_notes), meta.json stub, photos.json
      stub, fonts/ (dust, dustm, num, type, typer, form, formr)
- [x] voice (Chatterbox, 21 Dec): 44.9 s. small.en: 12/12 >= 0.89 (number formatting only). medium.en beam 5
      (audio/medium_check.py -> audio/voice_check_medium.json): line 8 'In the twenty-two percent bracket' heard 'and
      the 22% bracket' by small.en AND medium.en -> reworded 'Twenty-two percent bracket? About thirty. Plus any state
      tax.' and re-voiced (--only T08_22, KEEP_TAKES=1 voice). Line 6 small.en 'and the 12%' but medium.en 'in the 12%'
      (kept). Schedule SE, Medicare, Social Security, 92.35%, all numbers heard right.
- [x] word_times.py -> audio/words.json
- [x] make_board.py (bench, pie, tin, dough, crust, kraft, carton, card, powder), scene.py; 5 rounds of probes (one
      still per line + dense probes) + strips of every camera move. Fixes: hook tags hid the figures (now dusted labels
      left, figures right); D tags overlapped (narrow 3-5 line tags, measured); totals overlapped (fitted); hold keys at
      line ends (the spline left early and cut tags at the top); SE/income tags fade at line 8; F title items fade before
      the push to the boxes; veil 0.88 on boxes 1-3; G rows fitted, quarter wedge fitted in the box; placeholders for
      $400+ and $1,000+; line 10 frames $1,000+ first, pulls back when the boxes land.
- [x] meta.json (title = old title 46 chars, description 2,265 bytes, 11 tags, 6 localizations <= 55 chars,
      thumb_t 1.0, thumb_cut 1.0), photos.json (no photos; the Schedule SE drawing as a recreation; illustrations)
- [x] final render #1 stopped at ~50%: 2-3 s a frame. Cause: skia IMAGE SHADERS (img.makeShader as a paint fill) cost
      ~100 ms per textured tag/label in this skia build; replaced every one by clip + drawImageRect tiles (tile_rect /
      tex_fill): 0.25 s a frame. Lesson for the kit: never fill with makeShader; tile with drawImageRect.
- [x] final render #2 (211 s + 64 s captions): 29 frames + close crops checked. Fixed: the 22% tag showed ??% for the
      spoken 22% too (now two lines, only ≈30% waits for 'thirty'); veiled boxes 1-3 still faintly readable at the left
      edge on line 11 (veil 0.95). Loop seam: blurred mean diff 0.99/255, p99 3.
- [x] final render #3 (211 s + 63 s captions): 30 frames + close crops of out/final_captions.mp4 checked (top text
      >= 8 % at rest, nothing readable right of 88 % or left of 5 %, caption band 72-86 % plain bench, no colliding
      labels, placeholders until spoken, figures land whole). Loop seam: blurred mean diff 0.99/255, p99 3. Whole mix
      transcribes word for word (small.en beam 5; 'about thirty' written '$30').
- [x] film_spec.py -> pipeline/specs/116_side_hustle_tax.json, output/116_side_hustle_tax.mp4 (93.7 MB),
      output/116_side_hustle_tax_thumb.png (1.88 MB, 810x1440, looked at: question, pie and both figures read on a
      phone; thumb_cut 0.67 tried: dark seams on the bench, so 1.0). upload.build_body() description: 2,546 bytes.
- [x] credits.md (hand-written: no photos; the Schedule SE drawing; drawn items; fonts; voice). NOTE: `film_build.sh
      final` re-runs fetch_commons credits and overwrites credits.md: restore it from this version if re-rendered.
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 21 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column XL=-2300 (top down): A hook (frame 0 + loop), B SE TAX 15.3% + pastry strip (2-3), C recipe card (4),
D the working pie (5-8: tags above, pie, totals, 22% bracket, state tax).
Right column XR=2300 (top down): G the habit (12: SET ASIDE 25%+, open box TAX with a quarter), F estimated tax
(10-11: $1,000+, four boxes), E $400+ and the Schedule SE drawing (9).
Camera: A -> B (top, then all) -> C -> D (top, all, bottom) -> up-right to E -> F (top, then all, then the right column
of boxes) -> G -> left onto the frame-0 key of A (the last 0.6 s hold it frame by frame).
Performance: textures are tiled with drawImageRect (tile_rect / tex_fill); never fill with img.makeShader here
(~100 ms per item in this skia build).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/116/
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
- Old spec pipeline/specs/074_side_hustle_tax.py was only read, never run.
