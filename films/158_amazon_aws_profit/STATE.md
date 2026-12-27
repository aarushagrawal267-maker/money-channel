# 158_amazon_aws_profit: FINISHED (27 Dec 2026)

NEW topic (pillar business, currency USD). Airs Wed 13 Jan 2027 06:30 IST (Tue 12 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief158.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/158/.
STATUS: FINISHED. Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, fonts/ not in git yet).
No related long film (grep amazon films/*/meta.json: only 110, 119, 137, L028, none about Amazon).
Title (the working title, kept): "How Amazon Really Makes Money: AWS Is 57% of Profit" (51 characters).

## Research (27 Dec 2026): see facts.py docstring and script.json fact_notes
- Amazon Q4 2025 release (Feb 5 2026): sales $716.9B (NA 426.3, Intl 161.9, AWS 128.7 +20%), operating income $80.0B,
  AWS OI $45.6B (2024 $39.8B): every lead CONFIRMED (WebFetch of the release).
- Form 10-K 2025 (Amazon 2025 Annual Report PDF on q4cdn; signed Feb 5 2026), Note 10, $M: sales 426,305 / 161,894 /
  128,725 = 716,924; OI 29,619 / 4,750 / 45,606 = 79,975. The segments sum exactly to the consolidated figure, so the
  lead's "segment vs consolidated, an approximation" caveat is not needed: 57.0% of the whole. 18% and 57% CONFIRMED.
  Copy: scratch 158/dl_10k/ar2025.pdf (+ ar.txt). SEC EDGAR refuses this machine's curl (403); the PDF is the same 10-K.
- Changed: "shopping $588B" said as "Stores, ads and Prime ... $588 billion" (10-K: those segments are retail incl.
  sellers, advertising and subscriptions). Added (computed, asserted): OI per $100 of sales: AWS $35.43, NA+Intl $5.84.

## Look: THE COLD AISLE
A data hall at night seen from above: dark anti-static raised-floor tiles on a bright stringer grid, perforated tiles
glowing cold blue from the plenum, black server-rack roofs with blinking LEDs, a yellow fibre raceway that leads the
camera, a lifted floor tile with the cables under it, a parcel ("what people see"); white Oxanium stencil words,
thermal asset labels (Red Hat Mono), notes in Red Hat Text. TRUE SCALE: 1 square = $1B: sales 716.9 squares (588.2
parcels + 128.7 blue AWS tiles); the fibre leads to operating profit at the same scale, 80.0 squares (34.4 parcels +
45.6 blue); then two 10x10 grids of $1 squares: $35.4 vs $5.8 of operating profit per $100 of sales.

## Progress
- [x] research, facts.py, script.json (scratch 158/tools/make_script.py), beats 0 warnings (124 words, 14 lines)
- [x] fonts + fonts/LICENSES.txt (Oxanium 800/600, Red Hat Mono 600/700, Red Hat Text 500/700; sources scratch 158/fontsrc)
- [x] voice test (scratch 158/voicetest): "AWS" heard as AWS by medium.en; numbers fine
- [x] voice v1 (Chatterbox): small.en 1.00 x11, line 8 0.75 ("prophet": homophone of "profit"), 11 0.93 ("$35 a
      profit"), 13 0.95 ("the company"); medium.en beam 5: 1.00 x13, line 4 0.89 ("Amazon sales", the soft possessive).
- [x] final #1 (1345 frames): review clean, but the whole-mix check and slices heard line 13 as "To understand THE
      company" -> re-worded "To understand ANY company", re-voiced --only T05_lesson + KEEP_TAKES=1 voice (v2): 45.01 s;
      lines 13, 14 small.en + medium.en 1.00 (merged into audio/voice_check.json, voice_check_medium.json). VOICE FROZEN.
      words.json rewritten. (v1 takes: scratch 158/takes_v1)
- [x] make_board.py (floor, perf, square, parcel, rack), scene.py; probes (scratch 158/p1-p5.jpg), strips of every
      big move (scratch 158/strips1_0/1.jpg)
- [x] make_score.py, final_steps.sh, meta.json (scratch 158/tools/make_meta.py), credits.md, photos.json (no photos)
- [x] final #2 (1350 frames, render 353 s + captions 80 s): 25 frames (scratch 158/fin2/sheet0-1.jpg) + crops of final #1
      (fin1/crops.jpg, same picture): clean. Longest low-content run 0.8 s (the move into the sales field); loop seam
      3.15/255 (grain only); mix -15.0 LUFS, true peak -1.5 dBFS, ducked music stem -34.2 LUFS. Whole mix (final #1) by
      medium.en: word for word except a whole-file artifact "With $80 billion" (slices of the mix hear "Of").
- [x] film_spec.py -> pipeline/specs/158_amazon_aws_profit.json, output/158_amazon_aws_profit.mp4 (= out/final_captions.mp4,
      108 MB, 45.0 s), output/158_amazon_aws_profit_thumb.png (1.50 MB, 810x1440; thumb_t 1.6 = the hook frame, thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/158_amazon_aws_profit/final_steps.sh, then tools/film_spec.py.
No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
