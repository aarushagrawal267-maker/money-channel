# 175_youtube_1_65_billion: FINISHED (28 Dec 2026)

NEW topic (pillar case_study, currency USD). Airs Tue 19 Jan 2027 06:30 IST (Mon 18 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief175.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/175/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "Google Bought YouTube for $1.65B. Now It Makes $60B a Year" (58 characters; the working title).

## Look: THE BOX OFFICE AFTER THE LAST SHOW
A cinema box-office counter at night, seen from above: black terrazzo flecked with brass and marble chips, a backlit
white letterboard with black (and red) changeable letters for the hook and the lesson, rolls of admission tickets
(1 ticket = $1 billion: the 2006 price = 1 yellow ticket + 65% of a second, torn; 2025 revenue = 60 red tickets in
6 strips of 10), cream programme cards, red rubber stamps, grease-pencil marks, a brass ticket tray, warm booth lamps.

## Research (28 Dec 2026) -- details and quotes in facts.py
- Google press release, SEC 8-K Ex. 99.1, 9 Oct 2006: $1.65B stock-for-stock; founded Feb 2005; >100M views/day. CONFIRMED
- 'most expensive in eight-year history': NPR refused (403); CONFIRMED in Betanews 9 Oct 2006 ('largest acquisition')
- Fortune 9 Oct 2006 'never-profitable'; CBC 10 Oct 2006 (Cuban quote, 'countless lawsuits', 'too much?'). CONFIRMED
- 2025 YouTube revenue (ads + subscriptions) > $60B: Alphabet Q4 2025 release (SEC Ex. 99.1, 4 Feb 2026) and Pichai
  remarks (blog.google, 4 Feb 2026). CONFIRMED (Marketing Dive refused, 403)
- Q4 2025 YouTube ads $11.38B: CONFIRMED (9to5Google + Ex. 99.1 $11,383M); not used in the film

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (113 words, 13 lines, 4 takes); beats lint 0
- [x] voice test (scratch 175/voicetest, medium.en): all 9 hard lines heard right
- [x] voice (Chatterbox): small.en 1.00 on all 13 lines (audio/voice_check.json); gaps widened (make_script.py),
      KEEP_TAKES=1 voice: timeline 39.32 s; words.json written; medium.en beam 5 (audio/voice_check_medium.json):
      1.00 on 12 lines, line 6 0.82 = 'It's' for 'Its' (spelling of a homophone only). VOICE FROZEN.
- [x] fonts (fonts/LICENSES.txt), make_board.py (terrazzo, paper, brass, shadows), scene.py
- [x] probes p1-p4 + strips (scratch 175/): fixed B card overlap, E stamp over the figure, F/H card row collisions,
      the lesson card layout, cut board rows at the top (the question moved to its own small board; S frames
      anchored to the top); edge audit (scratch 175/tools/edges.py) 0 issues at rest
- [x] make_score.py (music stem -32.2 LUFS with --music-db -3.5), final_steps.sh, make_meta.py -> meta.json,
      photos.json (recreations: quote cards, slips), credits.md
- [x] final #1 (render ~6 min): 20 frames (scratch 175/fin1_a.jpg, fin1_b.jpg), crops1.jpg; noise_scan 0/156.
      Found: a sliver of 'FOR YOUTUBE . OCT 2006' at the top edge in the S frames (fixed: gap 600 + anchor top), the
      lesson board blank for 1.5 s before 'habit' (now 'A ?????,' placeholder + NOT A BUSINESS on 'profits')
- [x] final #2 (1180 frames, 39.23 s; mix -15.0 LUFS, music stem -32.2 LUFS): 25 frames (fin2_a.jpg, fin2_b.jpg):
      clean; noise_scan 0/156; loop seam 2.91/255 mean (grain only). Thumbnails compared (scratch 175/thumbs.jpg):
      cut 0.67 shows seams -> thumb_t 1.6, thumb_cut 1.0. Polish: the hook frame now holds to 5.5 s, then tilts.
- [x] final #3 (1180 frames, 39.23 s; mix -14.9 LUFS, peak -2.0 dBFS; music stem -32.2 LUFS): 21 frames (scratch
      175/fin3_a.jpg, fin3_b.jpg) + crops (crops3.jpg): clean (no text cut at rest, caption band empty, top margin
      clear, every figure lands on/after its word); edge audit 0 issues; noise_scan 0/156; loop seam 2.91/255 (grain)
- [x] film_spec.py -> pipeline/specs/175_youtube_1_65_billion.json, output/175_youtube_1_65_billion.mp4
      (= out/final_captions.mp4, 81.7 MB), output/175_youtube_1_65_billion_thumb.png (1.60 MB, 810x1440, thumb_t 1.6,
      thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/175_youtube_1_65_billion/final_steps.sh (delete audio/sfx_base.wav first), then
python3 make_meta.py 1.6 1.0 and tools/film_spec.py. make_score.py merges the booth sounds (ticket-roll ticks, letter
clicks, marker squeaks) into audio/sfx.wav (24-bit, round-trip asserted; build_sfx's own output kept as
audio/sfx_base.wav). audio/medium_check.py is a copy of 174's. No shared tool was changed.
