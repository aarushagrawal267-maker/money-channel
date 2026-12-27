# 163_nirma_vs_surf: FINISHED (27 Dec 2026)

NEW topic (pillar founder, currency INR). Airs Thu 14 Jan 2027 22:30 IST (12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief163.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/163/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "Nirma vs Surf: How a ₹3 Detergent Took On a Giant" (49 characters; the working title).

## Research (27 Dec 2026) -- details and quotes in facts.py
- 1969, government chemist (Mining and Geology), backyard in Ahmedabad, bicycle door to door: Business Today visual
  story (2023), The Better India (4 Feb 2019), Business Standard (4 Aug 2010; 403 here, confirmed via search excerpts).
- Price: Business Today Rs 3.50/kg vs Surf Rs 13; The Better India Rs 3, Surf Rs 10-15. Said "about three rupees";
  shown ABOUT ₹3 + "REPORTED ₹3–₹3.50". Business Standard's Rs 3 / Rs 13 text could not be read: not used from it.
- In the 1980s ahead of Surf: Business Standard (search excerpts), The Better India, INSEAD case abstract (2002).
- Wheel = HLL's low-price answer: strategy+business, Prahalad & Hart (10 Jan 2002); "launched in the 1980s": HUL's
  own brand page. Exact year (1985/87/88/95 in secondary sources) DROPPED. Market shares DROPPED.

## Look: THE WASH LINE
A whitewashed rooftop wall in Ahmedabad on a bright morning, straight on: lime plaster in warm sun with neem-leaf
shade drifting, the stair-tower overhang's shade at the top, coir washing lines on iron hooks, wet cotton cloths on
wooden pegs with every word block-printed in indigo and madder red, a concrete ledge (coin stacks, a tin basin of
yellow powder, a jute sack, a transistor radio), a bicycle's shadow. Daylight look (every recent film was at night).
Fonts: Alfa Slab One (fig), Khand (lab/labm), Hind SemiBold (note).

## Progress
- [x] research, facts.py, make_script.py -> script.json (123 words, 14 lines, 5 takes), beats lint 0 warnings
- [x] voice tests (scratch 163/voicetest, voicetest2): "Karsanbhai" heard right (1.00); "Hindustan Lever's Surf"
      heard "serve" (0.55/0.73) -> "Surf, from Hindustan Lever, cost about thirteen" (1.00)
- [x] voice v1 (Chatterbox, 38.85 s): small.en 1.00 x13, line 10 0.93 ("1980s" for "nineteen eighties": number
      format). medium.en beam 5 (audio/voice_check_medium.json): 1.00 x12, line 1 0.67 ("Surfs" for "Surf's":
      apostrophe), line 10 0.93 (number format). VOICE FROZEN. words.json written. Beats lint 0 warnings.
- [x] make_board.py (plaster, weave, concrete, dapple (unused), shadows), scene.py, probes p1a/p1b/p2a + strips1/2
      (scratch 163/): fixed blotchy leaf shade (removed), tile gaps (plaster pad 2.5 screen px), ledge texture clip,
      coins redrawn as separate coins, empty frames on lines 2 and 6 (cloths in earlier), B1 header fades at line 8,
      lesson cloths inside the safe box
- [x] make_score.py, final_steps.sh, make_meta.py -> meta.json (49-char title, 2,543-byte description), credits.md
- [x] final #1 (1165 frames, render 233 s + captions 74 s): 30 frames (scratch 163/fin1_a.jpg, fin1_b.jpg): clean
      layout; mix -15.0 LUFS, peak -1.7 dBFS, music stem -38.3 LUFS. Changed: the giant's sheet in B4 is labelled
      HINDUSTAN LEVER (not SURF), A2's HINDUSTAN LEVER prints at the line start (no blank sheet), music -4.5 dB.
      Every on-screen figure audited (scratch 163/tools/audit.py): 1, 3, 3.50, 13, 1/3, 1969, 1980s, 2002 -> facts.py.
- [x] final #2 (render ~4 min + captions 74 s): 30 frames (scratch 163/fin2_a.jpg, fin2_b.jpg) + close crops
      (crops2.jpg): clean. Mix -15.0 LUFS, peak -1.6 dBFS, music stem -36.8 LUFS. Loop seam 3.1/255 mean (grain).
      Changed: the 13 coins pour in over 'thirteen' .. 'third' (one at a time, 0.18 s fall), not all in 0.7 s.
- [x] final #3 (1165 frames, 38.83 s; captions 55 s): 16 frames (scratch 163/fin3_a.jpg): clean. Mix -15.0 LUFS,
      peak -1.5 dBFS. Loop seam 3.09/255 mean (grain only). Beats lint 0 warnings.
- [x] film_spec.py -> pipeline/specs/163_nirma_vs_surf.json, output/163_nirma_vs_surf.mp4 (= out/final_captions.mp4,
      94 MB), output/163_nirma_vs_surf_thumb.png (1.83 MB, 810x1440; thumb_t 0.0 = the hook frame, thumb_cut 0.67:
      the hook re-centred between the film's own shade bands, no visible seam; 1.0 and 0.72 compared in scratch
      163/thumbs.jpg)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/163_nirma_vs_surf/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py via 162).
Check: Business Standard (403 here) was read only through web-search excerpts; its Rs 3 / Rs 13 is NOT used (the
prices come from Business Today and The Better India). Business Today's page shows no date. Wheel's exact launch
year is disputed (1985/87/88/95 in secondary sources); only HUL's own "1980s" is shown.
