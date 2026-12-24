# 123_start_early: state (resume from here)

Remake of 018_start_early_us ("Start Investing at 25 vs 35: $792K vs $368K"). Pillar money_math (remake_queue), USD,
global viewer. Airs Fri 1 Jan 2027 06:30 IST (New Year's Eve, 8 pm ET): line 14 nods to it ("If investing is on your
list this year"). No new research: facts.py copies the old spec's fv(), arrays and asserts unchanged; every on-screen
string is pinned there.

## Look: THE ORGAN LOFT
A pipe-organ facade in a dark hall (oxblood wall with a faded gilt stencil behind it): a carved walnut case with
gilded fretwork and a frieze that reads SAME $300 EVERY MONTH. The facade is one rank of pipe PAIRS, one pair per
fifth birthday (30, 35 ... 65), each pair = Jake's tin pipe (left) + Maya's gilded pipe (right). A pipe's height is
that friend's balance at that age, to one scale (fv(); $792,037 = 3,600 world px); its dull spotted-metal FOOT (toe to
mouth) is the money put in by then, the polished body above the mouth is growth. Jake's slots at 30 and 35 are empty
holes. Ivory age plates on the toe board. Two hymn boards (number boards) hang in front for the hook: MAYA $792K,
JAKE $368K. The console below: drawstop knobs $300 (EVERY MONTH) and 7% (A YEAR, ASSUMED), a card on a cord (NOT
GUARANTEED). A gold thread levels Jake's 65 with Maya's 55; a red dashed ghost pipe shows what waiting CUTS OFF.
Fonts: Cinzel (Black = figures, Bold = inscriptions), Barlow Condensed (notes), Bebas Neue (captions).
Not used before: no organ / pipes / church-hall world in any film (films/*/scene.py + STATE.md grepped).

## Script (14 lines, 123 spoken words, one line per take) -- see script.json
1 Same $300 a month. One ends with more than double. / 2 At 65, about $792,000, versus $368,000. / 3 An example: both
invest monthly at an assumed 7% a year. / 4 Real returns vary; some years are negative. / 5 Maya starts at 25. /
6 Jake waits until 35. / 7 Both keep investing until 65. / 8 Maya puts in $144,000. Jake, $108,000. / 9 Only $36,000
more, yet she ends over $400,000 ahead. / 10 By 55, Maya already has what Jake ends with at 65. / 11 Ten years early. /
12 Compounding saves its biggest gains for the end. / 13 Waiting doesn't just delay them. It cuts them off. / 14 If
investing is on your list this year, start early, even small. (loops into 1)

## Progress
- [x] facts.py (old fv() + asserts verbatim, new checks, every on-screen string), script.json (+ fact_notes, lint
      clean), photos.json (no photos), fonts/ + LICENSES.txt (Cinzel instances made with fontTools installed only in
      scratch/123/pylib)
- [x] voice pretest (scratch vtest/, same seeds as the build): lines 2, 8, 9, 12, 13, 14 heard word for word by
      small.en AND medium.en (beam 5)
- [x] voice (Chatterbox, 24 Dec): 14 lines, 43.77 s, small.en 1.00 on every line at the first seed (no retries);
      medium.en beam 5 (audio/medium_check.py -> audio/voice_check_medium.json) 1.00 on every line
- [x] word_times.py -> audio/words.json
- [x] make_board.py (wood, wall, spot, gild, tin, fret, ivory), scene.py; 7 probe rounds; strips of the rewind
      (7.9-9.5) and the climb (16.9-20.5); edge check (scratch edgecheck.py): clean at rest except 1-2 transitional
      frames (hymn boards entering from the top at 40.9 while they come down; plate 25 at 43.10 one frame before the
      loop key lands)
- [x] make_score.py -> audio/score.wav (synthesised organ bed; ducked stem ~ -32 LUFS under the -15 LUFS mix)
- [x] meta.json (old title 42 chars, description 1,634 bytes, 10 tags, 6 localizations <= 55 chars, thumb_t 0.1,
      thumb_cut 1.0 provisional)
- [x] final #1 (scratch final.sh = film_build.sh final with `--music audio/score.wav` in the mix; 501 s render +
      ~100 s captions): 28 frames + crops of out/final_captions.mp4 checked; loop seam blurred mean diff 1.20/255,
      p99 4 (grain only); whole mix small.en beam 5 word for word. Fixed after it: the +$36,000 badge overlapped the
      put-in plates (plates 1,560 wide at x 3,790, badge at 2,320); hold on CUT OFF to the end of line 13 (the camera
      left at once and cut the crest at the top while moving); top band now the same dark walnut as the bottom band
      (no dark seam in a re-centred thumbnail); thumbnails compared at thumb_cut 1.0 and 0.66
- [x] final #2 (510 s + ~95 s): 30 frames checked; seam 1.20/255. Fixed after it: the hymn boards now lift and come
      back IN PLACE with a fade (flying in from above they crossed the crest inscription); hold to the end of line 12
      before the whip to CUT OFF
- [x] final #3 (486 s + ~80 s): 33 frames checked; seam 1.21/255. Fixed after it: the +$424K label and CUT OFF faded
      while the camera was already resting on the next picture (0.3 s ghosts at 29.2 and 39.5): both now fade during
      the moves. All ages on screen pinned in facts.py (HB_/TAG_/WAIT_/LEVEL_/SOONER_/LAST10_LABEL_/UNTIL_TXT)
- [x] final #4 (421 s render + 86 s captions, 43.77 s, 1080x1920, 1313 frames): 29 frames + crops of
      out/final_captions.mp4 checked (top text >= 7 % at rest, caption band = plain dark walnut, nothing readable right
      of 88 % / left of 5 % at rest, placeholders until spoken, figures land whole, no lingering ghosts); loop seam
      blurred mean diff 1.21/255, p99 4 (grain only); whole mix small.en beam 5 word for word
- [x] credits.md (hand-written, copied from scratch/123/credits.md AFTER final, which overwrites it)
- [x] thumbnails compared at thumb_cut 1.0 / 0.66 / 0.70 from final #4: 0.66 chosen (hook centred, the wood band
      matches so no seam; 1.0 leaves the bottom third as plain wood; 0.70 shows a half-faded fixed line)
- [x] film_spec.py -> pipeline/specs/123_start_early.json, output/123_start_early.mp4 (102.4 MB),
      output/123_start_early_thumb.png (1.57 MB, 810x1440, thumb_t 0.1)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 +
      out/final_captions.mp4 kept

DONE 24 Dec 2026 (not uploaded, not scheduled, not committed: audio/takes and fonts/ are NOT in git yet).
To rebuild the sound or the film: final_steps.sh = the steps of tools/film_build.sh final, with
`mix_soundtrack.py --music audio/score.wav --music-db -1 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03
--music-level 0.07 --music-eq-dip 4 --fade-in 0.05 --fade-out 0.6` (run make_score.py first). No shared tool changed.
- [ ] credits.md (copy scratch/123/credits.md AFTER final, which overwrites it), film_spec.py, cleanup

## Layout (scene.py)
World y down, toe board top at 0. Pair a at X(a) = (a - 25) / 5 x 600 (25 = 0 ... 65 = 4800); Jake's pipe X - 145,
Maya's X + 145. Tallest pipe 3,600 (Maya 65); the gold thread at -1,673 (Jake 65 = Maya 55). Case: left tower
-900..-250, right tower 5250..5900, fretwork -4020..-3720, cornice -4240..-4020, crest board 1200..4960 from -5250.
Console below the toe board: knobs at (700, 2860) and (2300, 2860), brass plates at 3500, the card at 4260.
Camera: frame(box, anchor, left) keys; left edges chosen to fall between age plates (L0 = 158 for frame 0, LE = 1380
for lines 8-12). Band: the bottom 34.5 % is the organ's plain lower case (world-anchored walnut, soft edge), the top
6.6 % a dark fade. Frame 0 = the finished facade + hymn boards; the clock rewinds after line 2 and runs again on lines
5-7; line 14 returns to the frame-0 key (last 0.6 s held frame by frame).

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/123/
- Do NOT upload / schedule / commit. Old spec 018 only read, never run.
