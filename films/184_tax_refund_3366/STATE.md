# 184_tax_refund_3366: FINISHED (31 Dec 2026)

NEW topic (pillar money_math, currency USD). Airs Fri 22 Jan 2027 06:30 IST (Thu 21 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief184.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/184/.
Not uploaded, not scheduled, not committed. Keep 14+ days from 145_tax_bracket_myth (8 Jan).
Title (working title kept): "Is a Big Tax Refund Good? The Average Was $3,366" (48 characters).

## Look: THE CLOCK ROOM AT NIGHT
Inside a brick clock tower at night, behind the lit opal-glass dial: cast-iron spokes split the glowing glass into 12
panes (one per month), the hour numerals soft shadows through the glass; below, the clock movement (brass wheels on a
green iron frame), the pendulum swinging, soot-dark brick, a keeper's notices. Type: black enamel on the lit glass,
cream sign paint on the brick, brass plates; accent brass gold (money), signal green (bigger paycheck), red (0%).
TRUE SCALE: the dial = the average 2026 refund ($3,366); each of its 12 panes = $280.50 (one month).

## Research (31 Dec 2026): see facts.py docstring
- IRS filing season statistics, week ending Oct 16, 2026 (page updated Nov 18, 2026): 110,802,000 refunds, average
  $3,366 (2025: $3,052, +10.3%), total $372.945B: all CONFIRMED. $280.50 a month = 3,366 / 12 (asserted).
- IRS Tax Withholding Estimator (Jun 27, 2026): "a bigger paycheck now but a smaller refund later"; "Check your
  withholding every January". IRS About Form W-4 (Dec 23, 2026). IRS Tax withholding (May 26, 2026). IRS Interest
  (Apr 26, 2026): overpayment interest starts no earlier than the due date; ~45 days administrative time.

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (121 words, 12 lines, 5 takes); beats lint 0
- [x] voice (Chatterbox, 39.78 s): small.en 1.00 on 11 lines, line 8 0.94 ("W4" vs "W four": right); medium.en beam 5
      1.00 on 11 lines, line 5 0.86 ("with held" written as two words: right). Line 12 first read "cheer our refund"
      (medium) -> reworded "cheer for a refund", T05 re-voiced (seeds fixed per line), 1.00. VOICE FROZEN;
      word_times.py -> audio/words.json. audio/voice_check.json = lines 1-9 of the first build + 10-12 of the re-voice.
- [x] fonts (Alfa Slab One, Bitter 800/650: fonts/LICENSES.txt), make_board.py, scene.py; probes p1-p4, strips
- [x] make_score.py (clock tick-tock = pendulum, celesta, 12 rising pane notes, tower bell), final_steps.sh;
      sound-only: mix -15.0 LUFS, music stem -32.0 LUFS, noise_scan 0/159
- [x] make_meta.py -> meta.json, credits.md (title 48 chars, description 2.1 KB, 6 localisations <= 60)
- [x] final #1 (349 s render, 1193 frames): 26 frames (scratch fin1/sheetA, sheetB) + full-res crops: fixed mortar
      stripes through the sign paint (mask 0.42 -> 0.16), line 3 / line 11 headings near the top edge (frames now hold
      the whole board), stub ring touching the next row, $280.50 alone for 1.2 s (trays come at the line start),
      winding barrel over the great wheel (removed), "ONE BIG REFUND IN SPRING" -> "A YEAR". Near-empty scan: none;
      loop seam 2.61 raw / 0.95 blurred; every on-screen figure re-read against facts.py
- [x] final #2 (308 s render): 28 frames (scratch fin2/sheetA, sheetB) + full-res crops: fixed the stub's red ring
      crossing the F of FEDERAL (now a squarish loop round the row), the IRS quote framed tighter (bigger type).
      noise_scan 0/158; near-empty scan none; loop seam 2.61 / 0.95
- [x] final #3 (328 s render, 1193 frames, 39.77 s, 1080x1920): 29 frames (scratch fin3/sheetA, sheetB) + full-res
      crops clean; every on-screen figure re-read against facts.py ($3,366, 110.8 million, $3,052, +10.3%, $280.50,
      12 months, 0%, Oct 16, 2026 / Oct 17, 2025, Nov 18, 2026); noise_scan 0/158 on final_captions.mp4 and on the
      output mp4; mix -15.0 LUFS, music stem -32.0 LUFS; near-empty scan none; loop seam 2.61/255 raw, 0.95 blurred
- [x] thumbnail: thumb_t 1.2, thumb_cut 1.0 (0.665 compared: black bands above and below the re-centred hook);
      810x1440, 1.44 MB
- [x] film_spec.py -> pipeline/specs/184_tax_refund_3366.json, output/184_tax_refund_3366.mp4 (72.0 MB, = the
      captioned final), output/184_tax_refund_3366_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4
      kept

To rebuild sound + film: films/184_tax_refund_3366/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 1.2 1.0 and tools/film_spec.py. make_score.py merges the small sounds into audio/sfx.wav (24-bit,
round-trip asserted). audio/medium_check.py is a copy of 123's. No shared tool was changed. Commit audio/takes,
audio/*.json, narration and fonts/ so the frozen voice survives.
Check: the figures are the IRS's cumulative 2026 filing-season statistics through Oct 16, 2026 (labelled on screen);
the IRS may post later weeks before the air date. The pay stub is a generic illustration (labelled). Air date 22 Jan
is exactly 14 days after 145_tax_bracket_myth (8 Jan).
