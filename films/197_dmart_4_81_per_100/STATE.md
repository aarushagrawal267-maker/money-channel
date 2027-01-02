# 197_dmart_4_81_per_100: FINISHED (2 Jan 2027 UTC)

NEW topic (pillar business, currency INR). Airs Mon 25 Jan 2027 18:30 IST (Mon 25 Jan, 8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief197.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/197/
Not uploaded, not scheduled, not committed.
Title: "How DMart Makes Money: ₹4.81 Profit on Every ₹100" (49 characters, the working title).

## Research (2 Jan 2027): see facts.py docstring
- NSE iXBRL (standalone, audited, FY2025-26) downloaded to scratch 197/dl1/xbrl.html; BRSR PDF to scratch 197/dl2/brsr.pdf.
  Every lakh figure of the lead matches; asserts in facts.py rebuild COGS, total expenses, PBT, net profit, the per-₹100
  split, 35.8 / 8.0 days. The two-decimal parts do not add to the paisa (95.37 + 4.81 = 100.18 vs 100.19): ROUNDED tag.
- 500 stores "as on 31 March 2026": BRSR p. 119 (assurance statement) + p. 85. Quote: BRSR p. 89.
- Q3 FY27 store count: no primary found (WebSearch x2); only a news site's "528" -> left out.

## Look: THE CRATE FLOOR AT NIGHT
A retail distribution centre's picking floor seen from straight above at night: power-floated grey concrete with saw-cut
joints, tyre scuffs and cool high-bay light pools over each cluster, dark between. Every word and figure is rolled on in
white / signal-yellow floor paint (wet sheen that dries); small print on white barcode crate labels; a clipboard for
the BRSR quote (recreation). TRUE SCALE: ₹100 of sales = a 10 x 10 block of ventilated plastic crates, 1 crate = ₹1:
85.70 slate grey (goods), 2.02 blue (staff), 4.43 orange (other expenses), 1.59 violet (depreciation + finance), 1.63 red
(tax), 4.62 yellow + a 0.19-crate yellow sliver of other income beside the block = ₹4.81 kept. Days: floor calendars,
1 square = 1 day (36 vs 8). No logo, store front, uniform colour (no green) or mascot.

## Progress
- [x] facts.py (asserts), make_script.py -> script.json (125 words, 12 lines), beats lint 0 warnings
- [x] voice test (scratch 197/vtest): "DMart" heard "DeMart" (ok); "D-Mart" -> "Demar" (bad): spoken keeps "DMart"
- [x] voice v1 (Chatterbox, 43.1 s): small.en 1.00 on 8 lines; line 5 0.91 ("two" heard "too"), 8 0.73
      ("Everyday" for "Every Day": formatting), 10 0.83 and 12 0.93 ("DeMart's"). medium.en beam 5 heard line 10 as
      "Stocks sold through" (could mislead: shares) -> line 10 re-worded "Goods sold through in about 36 days" and
      T05_turn re-voiced (--only): small.en 1.00 / medium.en 1.00 on lines 10-11. meta tail 1.2 -> 1.5 s (room for
      the swoop home), narration rebuilt with KEEP_TAKES=1: 43.20 s. VOICE FROZEN. audio/voice_check.json merged
      (the --only run had overwritten it with lines 10-11), audio/voice_check_medium.json, words.json.
- [x] make_board.py (floor, crate, wear, paper, board, rshadow, disc), fonts (Anek Latin x4, Source Serif 4; LICENSES)
- [x] scene.py; probes p1-p3 (scratch 197/p*.jpg), full-res full1.jpg, strips1.jpg. Fixed: frame-0 number beside
      PER / OF SALES (bigger block), floor darker + crate texture redone, drift keys pull out (k 0.985) instead of
      pushing past the margins, hold keys at each line end, lines 5-7 framings keep the last two crate rows whole,
      ROUNDED sticker on the key row (visible from line 4), other-income chip as a 0.19 part crate, NET PROFIT row in
      yellow, calendar outlines only for the counted days, E1/E2 gap 1400 (E1 off-frame in line 11), EDLC texts away
      in the quote close-up, the whole-block outline on "hundred", ending = F hold -> swoop over the floor -> frame 0
- [x] checks (scratch 197/scripts/checks.py: margins while resting, rule-5 echoes, near-empty frames): 0 problems
- [x] make_score.py, final_steps.sh (mix -15.0 LUFS, music stem -33.6 LUFS, noise_scan 0/172 on the first mix)
- [x] make_meta.py 1.0 1.0 -> meta.json (49-char title, 2,597-byte description, 6 localisations <= 58), credits.md,
      photos.json (no photos; recreations R0 world, R1 the BRSR clipboard page)
- [x] final #1 (10 min render, 1294 frames, 43.13 s): 30 frames every 1.5 s (scratch 197/fin1/sheet_a.jpg, sheet_b.jpg)
      + full-res crops (crops1.jpg). noise_scan 0/172; loop seam 2.98/255 raw, 0.81 blurred (grain only). Found:
      modulated textures tiled with overlap drew faint seam grids on the clipboard page / labels / paint wear (pad 0
      now); ~0.8 s of only a placeholder at the start of line 3 (STORES AT 31 MAR 2026 now paints on arrival); legend
      rows dim at the top of lines 5-7 frames (spot 0.24); the lesson's on-screen words echoed the voice ("THIN
      MARGIN", "DMART'S ... NUMBERS SHOW") -> "LOW MARGIN / + HIGH TURNOVER", "READ FROM THE FY2025-26 FILINGS"
- [x] final #2 (1294 frames, 43.13 s): 30 frames (scratch 197/fin2/sheet_a.jpg, sheet_b.jpg) + crops (crops2.jpg):
      clean; noise_scan 0/172; -15.0 LUFS, peak -1.6 dBFS; loop seam 2.97 raw / 0.81 blurred (grain). Found: three
      labels on screen for under 0.6 s before the camera moved on (B's AVENUE SUPERMARTS / STANDALONE tag, the 500
      dots key, both days' method labels) -> they now stick on earlier
- [x] final #3 (12 min render, 1294 frames, 43.13 s, 1080x1920, 30 fps): 30 frames every 1.5 s looked at by eye
      (scratch 197/fin3/sheet_a.jpg, sheet_b.jpg): clean. noise_scan 0/172; mix -15.0 LUFS, peak -1.6 dBFS, music stem
      -33.6 LUFS; loop seam 2.98/255 raw, 0.81 blurred (grain only); checks.py 0 problems (margins while resting,
      rule-5 echoes incl. joined type, near-empty frames). Every on-screen string comes from facts.py (asserted).
- [x] make_meta.py 1.0 1.0; film_spec.py -> pipeline/specs/197_dmart_4_81_per_100.json, output/197_dmart_4_81_per_100.mp4
      (= out/final_captions.mp4), output/197_dmart_4_81_per_100_thumb.png (810x1440, 1.63 MB, the frame-0 hook at 1.0 s)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav, audio/sfx_base.wav); out/final.mp4 +
      final_captions.mp4 kept

To rebuild sound + film: films/197_dmart_4_81_per_100/final_steps.sh, then python3 make_meta.py 1.0 1.0 and
tools/film_spec.py. audio/medium_check.py is a copy of 123's. No shared tool was changed. Commit audio/takes,
audio/*.json, narration and fonts/ so the frozen voice survives (not done: the brief says no commits).
