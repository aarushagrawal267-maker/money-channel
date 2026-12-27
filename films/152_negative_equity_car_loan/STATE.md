# 152_negative_equity_car_loan: FINISHED (27 Dec 2026)

NEW topic (pillar financing_traps, currency USD). Airs Mon 11 Jan 2027 18:30 IST (Mon 11 Jan, 8:00 am ET).
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
Title: "Underwater on Your Car Loan? 29.1% of Trade-Ins Are" (working title had 29.6%: Q2; Edmunds has since published Q3 2026).

## Research (27 Dec 2026): see facts.py and script.json fact_notes
- Edmunds Q3 2026 analysis (Oct 21, 2026, edmunds.com/car-news/Q3-2026-negative-equity-report.html; 403 here, read via
  WebSearch on edmunds.com + CBT News Oct 22, CarPro Oct 27, Epoch Times/ZeroHedge Oct 29, Dealership Guy Oct 22):
  29.1%, $7,107, $952/month, 8.1% APR, $16,610 interest, 91.2% 72+ months.
- Lead (Q2 2026: 29.6%, $6,884, Q1 $7,183, Q2 2025 $6,754): confirmed via CarPro's reproduction; superseded, not shown.
- Wayback fetch of the Edmunds pages was refused by the permission system: not used.

## Look: THE POOL AFTER CLOSING (from above)
Indoor public pool at night, lit from below: aqua water with moving caustics over white floor mosaic; cream deck tiles
with red deck paint (Titan One); black/red floor-mosaic numerals (Anton rasterised to 32-px tiles); foam kickboards
as cards (Gochi Hand marker); blue/white lane rope (72 floats = 72 months); toy cars on the pool floor; a white enamel
TRADE-IN RULES sign. True scale: 1,000 floor tiles, 291 red = 29.1%.

## Progress
- [x] facts.py, script.json (scratch 152/make_script.py), beats 0 warnings (120 words, 12 lines)
- [x] voice tests (scratch 152/vtest, medium.en: all 8 hard lines word for word)
- [x] voice (Chatterbox): small.en 1.00 x11, line 9 0.92 ("nine and 10"); medium.en beam 5 (audio/voice_check_medium.json)
      1.00 x12. meta tail 0.8 (loop: "join the | twenty-nine"). VOICE FROZEN: 37.93 s, 120 spoken words. words.json written.
- [x] fonts + LICENSES.txt; make_board.py textures (deck, floor, caustic, ink, foam, enamel)
- [x] scene.py (built from scratch 152/parts by parts/build_scene.sh); probes (scratch 152/p2.png, p3.png), strips
      (scratch 152/strips_0.jpg, strips_1.jpg), scratch 152/tools/check.py: rest frames clean (only mid-move flags)
- [x] make_score.py, final_steps.sh, meta.json (scratch 152/make_meta.py), credits.md
- [x] final #1 (1138 frames, render 661 s + captions 81 s): 24 frames + crops (scratch 152/fin1, crops1.png): longest
      near-empty 0.33 s; loop seam 1.93/255; whole mix by medium.en beam 5: word for word; mix -15.0 LUFS, music stem
      -35.3 LUFS. Fixes: near-empty frame as line 3 began (chart now starts on 'Long', LOAN OWED board earlier); B2 boards
      came back as ghosts during the pull-back (back later); caption band darker behind the fixed lines; music +2 dB;
      91.2% board now OF THEM TOOK 72+ MONTHS.
- [x] final #2: 22 frames + crops (scratch 152/fin2, crops2.png, full3.png): clean. Longest near-empty 0.33 s (the move
      to the sign); loop seam 1.90/255. Mix -15.0 LUFS, true peak -1.5 dBFS, ducked music stem -33.3 LUFS. Whole mix by
      medium.en beam 5 (scratch 152/mixcheck2.log): word for word.
- [x] final #3 (added EDMUNDS · Q3 2026 under the 91.2% board, so every figure has its date on screen): 20 frames
      (scratch 152/fin3): clean; longest near-empty 0.33 s; loop seam 1.91/255; mix -15.0 LUFS, true peak -1.5 dBFS.
- [x] film_spec.py (re-run after final #3) -> pipeline/specs/152_negative_equity_car_loan.json, output/152_negative_equity_car_loan.mp4 (= the
      captioned final, 95 MB), output/152_negative_equity_car_loan_thumb.png (1.88 MB, 810x1440; thumb_t 0.15,
      thumb_cut 1.0: 0.67 put the frame's dark top band as a bar across the middle)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/152_negative_equity_car_loan/final_steps.sh, then tools/film_spec.py.
scene.py is assembled from scratch 152/parts/*.py by parts/build_scene.sh (edit the parts, or scene.py directly).
No shared tool changed.
