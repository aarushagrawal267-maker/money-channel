# 178_card_vs_cash_spending: FINISHED (29 Dec 2026)

NEW topic (pillar financing_traps, currency USD). Airs Wed 20 Jan 2027 06:30 IST (Tue 19 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief178.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/178/.
Not uploaded, not scheduled, not committed.
Title: "Do You Spend More With a Credit Card? About 2x, MIT Found" (57 characters; working title had "Up to 2x",
changed to "About 2x": the average card bid was 2.1x the cash bid, so "up to" understated it).
Length 38.7 s (final_captions.mp4, 1160 frames), 114 spoken words, 14 lines.

## Look: THE OPEN WALLET
A giant cognac saddle-leather wallet opened flat, seen from above under a warm desk lamp at night: pebble grain,
cream saddle-stitched pockets, a soft vertical fold (the spine) between the two halves; silver-foil heat-stamped
figures, cream-printed labels, red-thread stitches as the pen marks; thermal receipts (mono print), kraft sealed-bid
envelopes, stylised $1 notes (no portrait, no real note design), a matte-black card (no brand). TRUE SCALE: 1 note =
$1: 29 notes (cash) vs 61 notes (card); two dashed "cash stacks" fit inside the card stack (2.1x).
Fonts: DM Serif Display (foil figures), Encode Sans Condensed Bold/SemiBold/Medium (labels), DM Mono Medium
(receipts), Nanum Pen Script (the handwritten limit).

## Research (29 Dec 2026): facts.py docstring
- Paper (Marketing Letters 12(1):5-12, Feb 2001) confirmed via Crossref; closed access (not readable here).
- Means from the first author's own MIT OCW lecture slides (15.821, Fall 2002): $29 cash, $61 card (rounded).
  MSU lead ($60-65 vs $28) blocked + secondary: replaced. Bloomberg clip (MIT News, Jan 15 2024) 'over 100% more'
  confirmed. MIT Spectrum Winter 1999 (Prelec quotes: sold-out Celtics games, 'more than twice', 'fifty cents').
  'Pain of paying': Prelec & Loewenstein 1998 (RePEc abstract). Second test (dinner): +36% / -13% ns (slides).

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (114 words, 14 lines, 5 takes); beats lint 0
- [x] voice run 1 (Chatterbox): small.en all 14 lines >= 0.92 (line 3 = 'M.I.T.' vs 'MIT' token only); timeline
      38.38 s. medium.en: line 10 'A car tap' for 'A card tap' -> line 10 re-worded 'Tapping a card stings less.'
      and T04_why re-voiced (--only T04_why), then KEEP_TAKES=1 voice
- [x] voice check merged (audio/voice_check.json: small.en, lines 1-8/12-14 run 1, 9-11 run 2): all >= 0.92;
      word_times.py -> audio/words.json; medium.en run 2 started (audio/voice_check_medium.json)
- [x] make_board.py (leather, thermal, kraft, note, card, ticket, shadows), scene.py
- [x] probes p1-p4 + strips (scratch 178/): receipt header cut at the top on line 4 (B framed whole), WHY? cut
      on line 10 (D framed whole), 2.1x placeholder at the top edge (no placeholder), 'THE CASH BID' touching
      the 2x tag (block left-aligned and raised), thin red outlines/stings/tick (thicker thread), blank receipts
      (paper feeds out as rows print; foil titles above), empty frame early in line 3 (envelopes slide in at
      once, wax seals press on 'sealed')
- [x] make_score.py (walking bass, e-piano ii-V-I-VI, brushes; flicks, printer, needles, beep, pen), final_steps.sh
- [x] medium.en run 2 (audio/voice_check_medium.json): 1.00 on 11 lines; line 1 0.84 = "Celtic's" (apostrophe),
      line 3 0.92 = 'MIT' vs 'M.I.T.' token, line 10 1.00 ('Tapping a card'); VOICE FROZEN
- [x] final #1 (1160 frames in 302 s; mix -15.0 LUFS, music stem -31.8 LUFS): 27 frames (scratch 178/fin1_a.jpg,
      fin1_b.jpg), crops (crops1.jpg); noise_scan 0/154; loop seam 3.25/255 mean (grain only); edge audit
      (scratch 178/tools/edges.py): 0 issues. Found: the line-2 red stitch under CASH OR CARD? too thin -> 24 wide
- [x] make_meta.py -> meta.json + credits.md; fonts/LICENSES.txt; thumbnail: thumb_t 1.6, thumb_cut 1.0 (0.67
      re-centring left a dark seam above and below the pocket; 1.0 = the hook frame as is, 1.78 MB)
- [x] final #2: 29 frames (scratch 178/fin2_a.jpg, fin2_b.jpg) clean; noise_scan 0/154; mix -15.0 LUFS; loop
      seam 3.25/255 (grain only); every figure from facts.py, each lands on/after its word (dashes before)
- [x] film_spec.py -> pipeline/specs/178_card_vs_cash_spending.json, output/178_card_vs_cash_spending.mp4
      (= out/final_captions.mp4, 87.7 MB), output/178_card_vs_cash_spending_thumb.png (810x1440, 1.78 MB)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/178_card_vs_cash_spending/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 1.6 1.0 and tools/film_spec.py. make_score.py merges the small sounds into audio/sfx.wav
(24-bit, round-trip asserted; build_sfx's own output kept as audio/sfx_base.wav). audio/medium_check.py is a copy of
123's. Note: chatterbox_film.py --only overwrites audio/voice_check.json with the re-voiced lines only; the file
here was merged by hand from both runs. No shared tool was changed. Commit audio/takes, audio/*.json, narration and
fonts/ so the frozen voice survives.
