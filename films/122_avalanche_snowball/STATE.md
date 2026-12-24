# 122_avalanche_snowball: state (resume from here)

Remake of 070_avalanche_vs_snowball ("Debt Snowball vs Avalanche: Which One Costs Less?"). Pillar financing_traps
(remake_queue), USD, global viewer. Airs Thu 31 Dec 2026 22:30 IST (noon ET, New Year's Eve). No new research:
facts.py copies the old spec's example, simulate() and asserts unchanged; track() replays the same model recording
balances (asserted equal to simulate()); every on-screen string is pinned there.

## Look: THE GOODS LINE AT DAWN
Two railway lines seen side on, one above the other, at dawn: the upper line (AVALANCHE) runs along the top of a
Victorian retaining wall of blue engineering brick (English bond, sandstone coping) against a navy-to-amber sky with
a distant parallax skyline and telegraph poles; the lower line (SNOWBALL) runs at the foot of the wall. Each method
is a steam tank engine (blue AVALANCHE, orange SNOWBALL) hauling the same three open coal wagons, CARD 24% / CAR 7% /
LOAN 12%; a wagon's coal heap is its balance, month by month, to scale (track()). One milepost plate = one month.
Order discs 1-2-3 ride on the wagons' lamp irons, a gold EXTRA flag on the target; a paid-off wagon lifts off the
train and leaves a PAID OFF board, the flag rolls to the next wagon. The trains stop at their own buffer stops
(DEBT-FREE, month 27 / 28); interest is two troughs of burning embers beyond the buffers, length to scale.
Fonts: Anton (signs, figures), Saira Stencil One (wagon stencils), Fira Sans (Extra) Condensed (notes).
Not used before: no railway / train / brick-viaduct world in any film (films/*/STATE.md, scene.py grepped).

## Script (14 lines, 120 spoken words, one line per take) -- see script.json
1 Same debts, same budget: one plan costs $1,000 more. / 2 An example: a credit card at 24%, / 3 a car loan at 7%, a
personal loan at 12%. / 4 $800 a month: every minimum, plus $220 extra. / 5 Avalanche: extra goes to the highest rate
first. / 6 Snowball: the smallest balance first. / 7 Clear one, and its payment rolls into the next. / 8 Month 7: the
snowball clears its first debt. / 9 The avalanche waits until month 24, / 10 but it's debt-free in 27 months. Snowball:
28. / 11 Interest: about $3,300 versus $4,300. / 12 A Northwestern study linked closing accounts, whatever their
balance, to clearing all debt. / 13 Lowest cost? Avalanche. Quick wins? Snowball. / 14 Next year, the best plan is the
one you finish. (loops into 1)

## Progress
- [x] facts.py, script.json (+ fact_notes, lint clean), meta.json (draft), photos.json (no photos), fonts/ + LICENSES.txt
- [x] voice tests (scratch vtest/): avalanche, snowball, Northwestern, APR, "Lowest cost? ..." heard right by small.en
      and medium.en (beam 5)
- [x] voice (Chatterbox, 24 Dec): 14 lines, 44.70 s, small.en 1.00 on every line
- [x] medium.en check (audio/medium_check.py -> audio/voice_check_medium.json): 1.00 on all 14 lines (line 3 heard
      "a car loan at $7, a personal loan at $12": Whisper's number formatting, the voice says "seven", "twelve")
- [x] word_times.py -> audio/words.json
- [x] make_board.py (brick, stone, ballast, plank, coal, embers, chips, smoke)
- [x] scene.py; 7 probe rounds, strips of every move (whip 4.3-6.0, 9.9-11, 16.2-17.2, 18.3-19.4, 26.6-28.2, 29-30,
      32.7-33.8, 37.1-38.1, 40.4-41.4, return 43.2-44.65); automatic edge check (scratch edgecheck.py): only two PAID OFF
      tags sliding out at the left while the camera tracks the trains
- [x] meta.json (old title 49 chars, description 2,132 bytes, 10 tags, 6 localizations <= 58 chars, thumb_t 0.1,
      thumb_cut 1.0), photos.json (no photos; illustrations listed), credits draft in scratch/122/credits.md
- [x] final #1 (354 s render + 96 s captions): 21 frames checked. Fixed after it: the two MONTH 24 tags overlapped
      (now one tag per payoff month, "MONTH 24 / CARD + LOAN PAID OFF", sized to its text); the bracket's dashed line
      ran through ABOUT $1,000 MORE (now broken around it); trough label moved off the dashed line's dot; added the
      gold rollover arc on line 7 ("its payment rolls into the next")
- [x] final #2 (405 s + 107 s): 29 frames checked; loop seam blurred mean diff 1.07/255, p99 4 (grain only); whole mix
      small.en beam 5 word for word. Fixed after it: line 13 left a black void under the two signs (terminus brick now
      runs further down, signs bigger and spaced)
- [x] final #3 (393 s + 116 s captions, 44.63 s, 1080x1920, 1339 frames): 22 frames + full-res crops of
      out/final_captions.mp4 checked (top text >= 7 % at rest, caption band empty dark, nothing readable right of 88 %
      or left of 5 % at rest, placeholders until spoken, figures land whole); loop seam blurred mean diff 1.06/255, p99 4
- [x] credits.md (hand-written, copied from scratch/122/credits.md AFTER `final`, which overwrites it)
- [x] film_spec.py -> pipeline/specs/122_avalanche_snowball.json, output/122_avalanche_snowball.mp4 (96.4 MB),
      output/122_avalanche_snowball_thumb.png (1.51 MB, 810x1440, thumb_t 0.1 = the hook; thumb_cut 0.66: the hook
      re-centred on the flat dark band, no seam; 1.0 also looked fine but left the bottom third empty)
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 24 Dec 2026 (not uploaded, not scheduled, not committed: audio/takes and fonts/ are NOT in git yet).

## Layout (scene.py)
World x: month m at x = 470 m (the engine's front). Start: trains at month 0 (tails at x ~ -4,800); budget sign hung
above the upper train. Terminus: avalanche buffer at month 27, snowball's at 28; both ember troughs start at x 13,640
(length = interest x 0.42); the red-brick terminus wall from x 16,300 (notice, two rule signs, painted lesson).
Y: upper rail 0, lower rail 2,700. Frame 0 = the end of the race (cold open); line 2 whips back to the start (trains
reset off screen at t_reset); race clock keys at the spoken months (7, 24, 27, 28); the last 0.6 s hold frame 0.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/122/ (vtest/, sim.py, edgecheck.py, seam.py, mixcheck.py,
  credits.md, fin1-3/ frames)
- No shared tool was changed.
- Do NOT upload / schedule / commit. Old spec 070 only read, never run.
- Textures tiled with drawImageRect (tile_rect); never image shaders.
