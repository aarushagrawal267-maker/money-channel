# 169_sebi_fno_0_5_percent: FINISHED (28 Dec 2026)

NEW topic (pillar markets, currency INR). Airs Sat 16 Jan 2027 22:30 IST (Sat 16 Jan, 12:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief169.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/169/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit them
so the frozen voice survives a machine change).
Title: "Do F&O Traders Make Money? Only 0.5% Profited 5 Years" (53 characters, the working title).

## Look: THE CHESS HALL AFTER THE LAST ROUND
A chess tournament hall at night seen from above: dark bottle-green felt tablecloths under warm pendant lamps, green
and buff roll-up vinyl boards, boxwood and ebony Staunton pieces, chess clocks with grey LCD faces, white carbon
scoresheets in pencil, table-number tents. TRUE SCALE hero: a 25 x 40 mat of 1,000 squares, one boxwood pawn per
square = the 13.25 lakh traders who traded all five years FY22-FY26 (1 pawn = 1,325 traders): 656 topple (lost every
year), 5 turn into gold queens (profit every year).

## Progress
- [x] research: SEBI primary PDFs downloaded to scratch 169/src (behaviour study Aug 2026, profitability study Aug
      2026, PR 20 Aug 2026, PR 23 Sep 2024); every lead confirmed (see facts.py)
- [x] facts.py, make_script.py -> script.json (120 words, 12 lines, 5 takes); beats lint 0 warnings
- [x] fonts: Rozha One (fig), Asap Condensed Bold/SemiBold/Medium (labb/lab/note), Handlee (pen); make_board.py
- [x] early Chatterbox tests (scratch 169/voicetest): SEBI -> 'Seebee' (heard 'CB' = see-bee); 'pawns' alone heard
      'ponds' -> 'chess pawns'; '656' -> 'six hundred and fifty-six'
- [x] voice v1 (39.95 s): small.en all >= 0.89 except line 7 0.80 ('F Y' tokens only; words right); medium.en beam 5
      heard line 11 'crore' as 'core' -> re-worded 'roughly', still 'core' -> 'around': T05 re-voiced
      (v1/v2 takes + checks in scratch 169/v1)
- [x] voice v3 FROZEN: 39.48 s timeline; small.en and medium.en beam 5: every line heard right (ratios 0.80-0.91 on
      lines 2, 6, 7 are only 'Seebee'/'CB' and 'F Y'/'FY22' tokens); words.json written
- [x] scene.py: probes p1-p4 + strips (scratch 169/): hook vignette (queen among red pawns) enlarged; B's round cards
      'ROUND n' too small and unlit years ghosted -> years only, always in ink, gold rule + green tick when lit; hook
      source peeked into B -> B moved down; the 656 card hid the red block -> 656 heading above the mat, then a
      pull-back to the whole mat (top 65.6% red); the 5 card's words overflowed -> wider card; D's heading peeked
      into L5 and the C5 card into D -> D 600 lower, E anchored top; D was near-empty for 1.5 s -> captured pawns
      drop in from the line start; 88% collided with KEPT TRADING -> measured layout; H's SEBI quote overlapped the
      costs tray -> quote under BEFORE COSTS, both fade as the costs come in; L11 frame includes the board strip
- [x] make_score.py (D minor, 85 bpm: tick-tock, felt piano, pawn clicks/knocks, five chimes, riser, chords),
      final_steps.sh, make_meta.py -> meta.json (thumb 1.6 / 1.0 for now), credits.md, fonts/LICENSES.txt
- [x] audit (scratch 169/tools/audit.py): every on-screen figure from facts.py, each lands on/after its word
- [x] final #1 (1184 frames, render 294 s + captions 65 s; mix -15.0 LUFS, music stem -33.1 LUFS): 31 frames (scratch
      169/fin1_a.jpg, fin1_b.jpg), close crops (crops1.jpg), disclaimer crop (disc.jpg): clean on margins, band and
      top. Loop seam 3.2/255 mean, 0.65 after a 6 px blur (grain only). Found: D still sparse before '1.8' -> MORE THAN
      and LAKH CRORE land at the line start (only the figure waits for its word)
- [x] thumbnails compared (scratch 169/thumbs.jpg, cut 0.67 vs 1.0): the re-centred one shows a dark seam at the top
      -> thumb_t 1.6, thumb_cut 1.0
- [x] final #2 (1184 frames, 39.47 s; render 298 s + captions 66 s; mix -15.0 LUFS, music stem -33.1 LUFS): 32 frames
      (scratch 169/fin2_a.jpg, fin2_b.jpg): clean (no text cut at the edges at rest, caption band empty, D no longer
      sparse, every figure lands on/after its word). Loop seam 3.2/255 mean, 0.65 after a 6 px blur (grain only).
- [x] film_spec.py -> pipeline/specs/169_sebi_fno_0_5_percent.json, output/169_sebi_fno_0_5_percent.mp4 (=
      out/final_captions.mp4, 97 MB), output/169_sebi_fno_0_5_percent_thumb.png (1.59 MB, 810x1440; thumb_t 1.6,
      thumb_cut 1.0)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/169_sebi_fno_0_5_percent/final_steps.sh, then python3 make_meta.py 1.6 1.0 and
tools/film_spec.py. No shared tool changed (audio/medium_check.py is a copy of films/123_start_early/audio/medium_check.py).
Check: the 85% is SEBI's own rounding of 84.6% (both on screen); 'around Rs 25,000 crore a year' is FY25 and FY26
(labelled); the Moneylife lead is cited to SEBI's own study instead (Moneylife refuses this machine).
