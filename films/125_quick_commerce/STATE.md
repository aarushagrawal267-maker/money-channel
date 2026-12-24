# 125_quick_commerce: state (resume from here)

Remake of 058_quick_commerce ("How Does 10-Minute Delivery Make Money? (India)"). Pillar business (remake_queue), INR,
India story for a global viewer. Airs Fri 1 Jan 2027 22:30 IST (noon ET). No new research: facts.py copies the old
spec's constants, source comments and asserts unchanged; every on-screen string is pinned there.

## Look: THE TEN-MINUTE CITY
An invented Indian city at night seen from straight above, mapped in light (make_board.py: city.png = dense flat roofs
with black water tanks, stair rooms, AC boxes, lit skylights, sodium-lit main streets every ~1,024 world px, written to
city_grid.json so rider trails follow them; sea.png the bay; trees.png parks). scene.py adds the bay (west) with a
necklace of promenade lamps and fishing-boat lights, a lake (east), parks, traffic on the main streets; dark stores =
cool-white roofs that switch on; dashed cyan 10-minute rings; warm headlight trails; neon words (Tilt Neon) and lit
figures (Archivo Extra Condensed), notes in IBM Plex Sans Condensed. Colours: cyan / white / red (loss) / green
(profit); no brand colours, no logos.
Not used before: no city map / night aerial / neon world in films 103-124, L022-L025 (STATE.md grepped). Fonts new.

## Script (13 lines, 120 spoken words, 43.55 s, one line per take) -- see script.json
1 Swiggy's 10-minute grocery delivery lost about ₹69 per order. / 2 Why keep going? / 3 It runs on dark stores: small
warehouses minutes from your door. / 4 Blinkit has 2,751. Instamart, 1,240. / 5 Instamart's average order? About ₹500.
/ 6 Small baskets, many trips: 130 million orders in three months. / 7 Each must cover rent, packing and a rider. /
8 The catch: Instamart's adjusted loss was ₹895 crore. / 9 A crore is 10 million: about ₹69 per order. / 10 Blinkit,
with over twice the stores, made an adjusted profit: / 11 under ₹1 per ₹100 sold. / 12 The bet: more orders per store
make each order cheaper. / 13 Not proven yet. Until then, someone pays for those ten minutes. (loops into 1)

## Layout (scene.py)
Columns: bay x -3200..200 (A, C, G/H), city x 2900..6300 (B, D, F), lake side x 9200..12600 (K on land; I/J over the
lake). Rows ~ y -21000 (A, B), -14300 (C, D, K), -7800 (F, G, I), -4200 (H, J). E = pull-back over the city column
(zoom 0.48). Line 13: K -> whole city (zoom ~0.16, every store + ring + trail) -> A (last 0.6 s hold the frame-0 key).
Bands: dark city below 65.5 %, dark fade above 6.1 %; two fixed lines at 67.8 / 70.0 %.

## Progress
- [x] facts.py (old constants + asserts verbatim, spoken forms, every on-screen string, the tally unit)
- [x] script.json (+ fact_notes), photos.json (no photos: the two old photos do not fit, see Notes), meta.json (draft)
- [x] fonts/ (fig, head = Archivo static instances; neon = Tilt Neon; note/noteb = IBM Plex Sans Condensed; cond =
      Bebas Neue for captions) -- LICENSES.txt still to write
- [x] voice pretest (scratch 125/vtest): 'Swiggy's' heard 'Sweetie's' at seed 1000 (fine at 1001-1003 and as
      'Swiggee's'); 'crore' heard 'core' at seed 8000 (fine at 8002); others word for word
- [x] voice (Chatterbox, 24 Dec): small.en 1.00 on lines 2-13; line 1 kept 'Sweetie's' (0.9 passed the build's
      threshold) -> respelled 'Swiggee's' in spoken, `--only T01_hook`, KEEP_TAKES=1 voice: 43.55 s; small.en and
      medium.en (beam 5) both hear "Swiggy's ..." on line 1 and every other line word for word (1.00)
- [x] word_times.py -> audio/words.json
- [x] fonts/LICENSES.txt
- [x] make_board.py (city.png + city_grid.json, sea.png, trees.png), scene.py; 3 probe rounds (one still per line),
      strips of every camera move; fixed after them: bay frames too flat (coast moved next to the type column, sea
      brighter, boat lights), line-2 camera pulled out instead of in, the tally's right margin, the grid layout, THE BET
      redrawn as wedges of the store's light (the first version read like a circuit board), E stores off the labels,
      chunky promenade lamps, unlit stores as plain roofs; edge check (scratch 125/tools/edgecheck.py): 0 issues at rest
- [x] make_score.py -> audio/score.wav (FM e-piano arpeggio + pad + clock tick + low pulse, 64 beats = the film,
      loops; darkens on "The catch", opens on Blinkit): stem -18.9 LUFS, TP -6.0 dBFS, no clipping, energy above
      4 kHz ~0
- [x] meta.json (old title 47 chars, description ~2,000 bytes, 10 tags, 6 localizations <= 56 chars), credits.md
      draft in scratch 125/credits.md (copy AFTER final, which overwrites credits.md)
- [x] final #1 (428 s render + 92 s captions, 43.55 s): 28 frames + crops of out/final_captions.mp4 checked; seam
      blurred mean diff 0.90/255, p99 3 (grain); mix -14.9 LUFS, TP -2.3 dBFS, no clipping, music -34.1 LUFS (raised
      2 dB for #2); whole mix small.en beam 5 word for word (digits vs words only). Fixed after it: neon flicker went
      fully dark for a frame on the spoken word (PACKING at 21.8): now lit at once with a brightness stutter; the
      tally's spotlight dimmed BLINKIT more than INSTAMART (now even); music -4 dB instead of -6
- [x] final #2 (458 s + 97 s): 33 frames checked. Fixed after it: labels on screen too briefly before the camera left
      (the Blinkit lines 0.34 s, the ILLUSTRATION note 0.58 s, RIDER 0.47 s): every cluster now holds until just
      before the next line (F and the grid until 0.1 s into it); I and J merged into one tall lake cluster (line 11
      slides down it, so ₹184 CRORE stays up); THE CATCH / THE BET / BLINKIT switch on as the camera arrives; the K
      frame for line 13 widens to keep = CHEAPER PER ORDER
- [x] final #3 (426 s render + 107 s captions, 43.53 s, 1080x1920, 1306 frames): 34 frames + full-res crops of
      out/final_captions.mp4 checked (top text >= 7 % at rest, caption band plain dark city, nothing readable right of
      88 % / left of 5 % at rest, placeholders until spoken, figures land whole, no ghost flashes); edge check 0 issues;
      loop seam blurred mean diff 0.93/255, p99 4 (grain only)
- [x] sound fix after #3 (no re-render; new mix muxed into out/final.mp4 and out/final_captions.mp4 with -c:v copy):
      small.en heard "Linkit" twice in the whole mix: the camera whooshes sat on the first word of lines 4 and 10;
      whooshes now end before a line starts (or drop to 0.18 when the move starts with the line). Whole mix: small.en
      word for word, medium.en word for word but "croire" for "crore" once (spelling; the clean line is "crore").
      Mix -14.9 LUFS, TP -1.8 dBFS, no clipping, >8 kHz 0.3 % of energy; music stem -32.1 LUFS ducked
- [x] credits.md (hand-written, copied from scratch 125/credits.md AFTER final)
- [x] film_spec.py -> pipeline/specs/125_quick_commerce.json, output/125_quick_commerce.mp4 (88.8 MB),
      output/125_quick_commerce_thumb.png (1.68 MB, 1080x1920, thumb_t 0.1, thumb_cut 0.66; compared with 1.0 and 0.70:
      1.0 leaves the bottom 35 % dark, 0.70 cuts the fixed line in half; 0.66 centres the hook, read at 270x480).
      upload.build_body() dry run (nothing uploaded): description 2,269 bytes
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 +
      out/final_captions.mp4 kept

- [x] coordinator fix (24 Dec): line 10 had ~2 s of near-empty frame (BLINKIT header only). Added two to-scale store
      bars in the same cyan (BLINKIT · 2,751 over INSTAMART · 1,240) growing on 'with', OVER 2× on 'twice' (facts.py
      TWICE_TXT, ratio 2.22 asserted); the profit block and the grid moved down. Line 9: the calculation line, the
      –₹69 slot and the ring now arrive with the camera, so 1 CRORE = 10 MILLION is never alone. Picture-only final #4 (494 s render + 106 s captions, 43.53 s; frames 27.0-29.0 and 31.0-34.0 of output/125_quick_commerce.mp4 checked; seam 0.93/255)
      (same voice, same audio/mix.m4a, md5 d2685f19...), then film_spec.py again.

DONE 24 Dec 2026 (not uploaded, not scheduled, not committed: audio/takes and fonts/ are NOT in git yet).
To rebuild the sound or the film: final_steps.sh (= tools/film_build.sh final with make_score.py and
`mix_soundtrack.py --music audio/score.wav --music-db -4 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03
--music-eq-dip 4 --fade-in 0.02 --fade-out 0.02`). No shared tool changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/125/ (fonts/, vtest/, load.py, voice logs, round-1 voice files)
- Photos not used: grocery_shelves_produce_crates.jpg shows a Norwegian shop's KR/KG price cards (not India);
  online_shopping_phone_cart.jpg shows a Dutch shop site. Neither fits; no thumbnail photo either (upload.py would
  credit a photo that is not in the film).
- chatterbox_film.py --only rewrites audio/voice_check.json with only the re-voiced lines: merge with the old file.
- Do NOT upload / schedule / commit. Old spec 058 only read, never run.
