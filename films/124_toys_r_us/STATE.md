# 124_toys_r_us: state (resume from here)

Remake of 066_toys_r_us ("Why Did Toys R Us Go Bankrupt? Debt From a Buyout"). Pillar case_study (remake_queue), USD,
global viewer. Airs Fri 1 Jan 2027 18:30 IST (8 am ET). No new research: facts.py copies the old spec's constants,
source comments and asserts unchanged; every on-screen string is pinned there.

## Look: THE STOCKROOM AFTER CLOSING
The back stockroom of a big toy store at night: blue-and-orange steel pallet racking against a painted concrete-block
wall, caged lamps, hanging aisle signs on chains. Bay A holds the year's money as kraft toy cartons (1 CARTON = $10M):
fiscal 2016 operating profit (46) over interest (45.7, strapped red for the lenders). Bay B is the company's own racking
(header TOYS "R" US): a chain hoist loads charcoal DEBT crates (1 CRATE = $100M), the orange beams bow. Bay C: interest
in fiscal 2004 / 2005 (13 / 39.4 cartons) and 735 store parcels that take red CLOSED stamps. Photos taped to the wall.
Fonts: Sofia Sans Condensed (signs, figures), Stardos Stencil (crates), Permanent Marker (the SOLD tag).
Not used before: no stockroom / racking / carton world in any film (films/*/STATE.md grepped).

## Script (12 lines, 125 spoken words, one line per take, 41.46 s) -- see script.json
1 Toys "R" Us made $460 million in operating profit. / 2 Interest ate $457 million of it. / 3 In 2005, Bain Capital,
KKR and Vornado bought it for $6.6 billion. / 4 A leveraged buyout: much was borrowed, put on the company itself. /
5 Debt jumped from $2.3 billion to nearly $6 billion. / 6 Yearly interest tripled, to $394 million. / 7 By 2016, it
still owed $4.8 billion. / 8 12 years after the buyout, it filed for Chapter 11. / 9 It moved to close all 735 U.S.
stores. / 10 Big-box and online rivals hurt too; debt was a big part. / 11 Before you borrow, ask: could you still pay
in a bad year? / 12 Debt never takes a year off. Just ask... (loops into 1)

## Layout (scene.py)
World y down, floor 0. Bay A posts x -1850 / 1850 (beams -1600, -3260, -4920; headline sign above); bare wall with
P01 + SOLD tag at x 4400 (lesson sign high above it, y -9150); bay B posts 7000 / 10700 (beams -1350, -2630, -3910,
-5190; DEBT header sign above, the rival signs above that); bare wall; bay C posts 12300 / 16000 (beams -1600, -3260,
-4920, -7320; P02 above). Bays are far enough apart that a framed bay never shows a neighbour's lettering.
Camera: frame(box) keys (lettering between 8 % and 64 % of the height, 6 % and 86.5 % of the width); A (frame 0) ->
wall (3) -> B (4-5) -> C (6) -> B (7-8) -> C top (9) -> B top (10) -> lesson (11) -> the whole room -> A (12; the
last 0.6 s hold the frame-0 key frame by frame). Bands: dark wall below 65.5 %, dark fade above 6.1 %.

## Progress
- [x] facts.py (old constants + asserts verbatim, date checks, spoken forms, every on-screen string, the two units)
- [x] script.json (+ fact_notes), photos.json (P01 store front JeepersMedia CC BY 2.0, P02 going out of business
      watts_photos PD), fonts/ + LICENSES.txt, meta.json (draft)
- [x] voice pretest (scratch vtest/, same seeds as the build): lines 1, 3, 4, 8, 9, 10, 12 heard word for word by
      small.en and medium.en (beam 5): Toys R Us, KKR, Bain Capital, Vornado, leveraged buyout, Chapter Eleven, U.S.
- [x] voice (Chatterbox, 24 Dec): 12 lines, 41.46 s, small.en 1.00 on 11 lines, 0.94 on line 3 ("oh" in "twenty oh
      five" vs "2005": number formatting only); medium.en beam 5 (audio/medium_check.py -> audio/voice_check_medium.json)
      word for word on all 12 (line 3 0.94, same formatting)
- [x] word_times.py -> audio/words.json
- [x] make_board.py (wall, floor, kraft, crate, manila), scene.py; 2 probe rounds (one still per line), strips of every
      move; bays spaced after round 1 (neighbouring signs showed cut at the right edge); edge check (scratch
      edgecheck.py): 0 issues over 1,484 lettering boxes at rest
- [x] make_score.py -> audio/score.wav (music box + pad, 64 beats = the film, loops; runs down on "Chapter Eleven"):
      stem -17.6 LUFS, TP -6 dBFS, no clipping, no energy above 4 kHz; mix without --music-level (its slow leveller made
      the loop seam jump), music-db -6 -> ducked music -32.8 LUFS under the -14.8 LUFS mix, TP -1.9 dBFS
- [x] meta.json (old title 49 chars, description 2,181 bytes, 10 tags, 6 localizations <= 55 chars)
- [x] final #1 (856 s render + ~100 s captions): 25 frames + full-res crops of out/final_captions.mp4 checked (top
      text >= 7 % at rest, caption band plain dark wall, nothing readable right of 88 % / left of 5 % at rest,
      placeholders until spoken, figures land whole); loop seam blurred mean diff 0.69/255, p99 3. Fixed after it: the
      chains of beam-hung signs started 400 px above the beam and drew thin lines through the cartons / parcels above
      (now hooked on the beam face); mix without the slow leveller (the music came in louder at frame 0 than at the
      end); thumbnails compared at thumb_cut 1.0 / 0.66 (0.66 chosen: hook centred, smaller dark bands, no seam)
- [x] final #2 (666 s render + 99 s captions, 41.46 s, 1080x1920): 27 frames + full-res crops of
      out/final_captions.mp4 checked (chains now hooked on the beams, no lines through the cartons / parcels; top text
      >= 7 % at rest; caption band plain dark wall; nothing readable right of 88 % / left of 5 % at rest; placeholders
      until spoken; figures land whole; only flip frames of 0.12 s when a sign's figure changes); loop seam blurred mean
      diff 0.69/255, p99 3 (grain only); whole mix small.en beam 5 word for word (digits vs number words only); mix
      -14.8 LUFS, TP -1.9 dBFS, no clipping, music -32.8 LUFS, loop RMS 0.040 -> 0.036
- [x] credits.md (hand-written, copied from scratch/124/credits.md AFTER final, which overwrites it)
- [x] film_spec.py -> pipeline/specs/124_toys_r_us.json, output/124_toys_r_us.mp4 (100.5 MB),
      output/124_toys_r_us_thumb.png (1.61 MB, 810x1440, thumb_t 0.1, thumb_cut 0.66; looked at: question + $460M vs
      $457M read on a phone). upload.build_body() description (dry run, nothing uploaded): 2,811 bytes
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 +
      out/final_captions.mp4 kept

DONE 24 Dec 2026 (not uploaded, not scheduled, not committed: audio/takes and fonts/ are NOT in git yet).
To rebuild the sound or the film: final_steps.sh (= tools/film_build.sh final with make_score.py and
`mix_soundtrack.py --music audio/score.wav --music-db -6 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03
--music-eq-dip 4 --fade-in 0.02 --fade-out 0.02`; no --music-level: its slow leveller breaks the loop). No shared tool
changed.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/124/ (vtest/ pretest, edgecheck.py, audiocheck.py, seam.py,
  mixcheck.py, hits.py, credits.md, fin1/ fin2/ frames)
- Textures tiled / sampled with drawImageRect (tile_rect, sample_rect); never image shaders.
- Do NOT upload / schedule / commit. Old spec 066 only read, never run.
