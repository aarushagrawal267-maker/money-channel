# 173_flipkart_walmart_1_lakh_crore: FINISHED (28 Dec 2026)

NEW topic (pillar business, currency INR). Airs Mon 18 Jan 2027 18:30 IST (8:00 am ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief173.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/173/.
Not uploaded, not scheduled, not committed (audio/takes, audio/*.json, narration, fonts/ not in git yet: commit
them so the frozen voice survives a machine change).
Title: "Why Walmart Paid ₹1.05 Lakh Crore for Flipkart" (46 characters; the working title).

## Look: THE BINDERY
A bookbinder's bench at night, seen from above: the whole ground is one huge sheet of indigo marbled endpaper
(stone-pattern veins in saffron and cream), with book-cloth boards (saffron, teal, plum, bottle green) whose words
and figures are hot-stamped in gold foil, cream paper slips in black type, a brass foil die, a bone folder.
TRUE SCALE hero: stacks of cloth books, 1 book = $1 billion: 20.8 books for all of Flipkart in May 2018 (the bottom
16 gold-spined = Walmart's ~77%, ~$16 billion), and a 35-book stack for the Jul 2023 valuation; a 10 x 10 book-cloth
swatch card for PhonePe's ~45% of UPI transactions (Nov 2026).

## Progress
- [x] research: Walmart release (9 May 2018), PTI via Millennium Post (9 May 2018), AFP via Phys.org (PDF in
      scratch 173/src/), The News Minute (1 Apr 2016), Bloomberg via Yahoo (30/31 Jul 2023), Inc42 (15 Dec 2026)
      + productgrowth.in cross-check (NPCI table); facts.py with asserts
- [x] early voice test (scratch 173/voicetest): 'PhonePe' heard 'PhonePee' -> spoken 'Phone Pay'; 'UPI' fine
- [x] make_script.py -> script.json (122 words, 12 lines, 4 takes); beats lint 0 warnings
- [x] voice v1 (Chatterbox): small.en all 1.00 except line 5 ('it bought' heard 'id bought') -> line 5 re-worded
      ('Flipkart bought'), T02_start re-voiced (--only), KEEP_TAKES=1 voice: timeline 41.95 s; voice_check.json
      merged (v1 lines 1-3, 7-12 + v2 lines 4-6); words.json written
- [x] medium.en beam 5 (audio/voice_check_medium.json): 1.00 on 1-3, 6-8, 10-12; 4 0.89 ('Bini' spelling), 5 0.50
      and 9 0.75 are tokenisation only ('startup'/'PhonePay' as one word; line 5 also 'payment' for 'payments', the
      s merged into 'start-up') -> voice FROZEN
- [x] fonts (fonts/LICENSES.txt: Fraunces, Alegreya Sans SC with lining figures), make_board.py (marble, cloth,
      paper, shadows), scene.py; probes p1-p6, strips (scratch 173/); edge audit (scratch 173/tools/edges.py)
      0 issues at rest; figure audit: every figure from facts.py, each lands on/after its word
- [x] make_score.py, final_steps.sh, make_meta.py -> meta.json (thumb 1.6 / 0.67 for now), credits.md
- [x] final #1 (1258 frames, render 426 s + captions 89 s): 30 frames (scratch 173/fin1_a.jpg, fin1_b.jpg), crops
      (crops1.jpg). Found: the thread spool peeked over the PhonePe tab; and audio/sfx.wav was GARBLED: build_sfx.py
      writes 24-bit PCM, the make_score.py merge (copied from 172) read it as 16-bit (62.9 s of noise bursts) ->
      make_score.py now reads/writes 24-bit (read_wav, round-trip assert); stamp gain 0.22 -> 0.15
- [x] final #2 (render 420 s): 23 frames (fin2_a.jpg): clean except the moved spool now cut at the frame edge in
      lines 6-7 and gold flakes at the E frame's left edge -> spool and flakes moved above the lesson (pull-back only)
- [x] thumbnails compared (scratch 173/thumbs.jpg): cut 0.67 keeps the hook centred -> thumb_t 1.6, thumb_cut 0.67
- [x] final #3 (render ~420 s): 23 frames (fin3_a.jpg) + crops (crops3.jpg): props clean; loop seam 3.37/255 mean
      (grain); found '80 MILLION+' touching the catalogue cover's tooled gold rule -> set as 80 / MILLION+ / PRODUCTS
      (two rows, centred inside the frame; MILLION+ lands on 'million')
- [x] final #4 (1258 frames, 41.93 s; mix -15.0 LUFS, peak -1.3 dBFS; music stem -32.6 LUFS): 24 frames (fin4_a.jpg):
      clean (no text cut at rest, caption band empty, top margin clear, every figure lands on/after its word; edge
      audit 0 issues); loop seam 3.37/255 mean (grain only)
- [x] film_spec.py -> pipeline/specs/173_flipkart_walmart_1_lakh_crore.json, output/173_flipkart_walmart_1_lakh_crore.mp4
      (= out/final_captions.mp4, 93.5 MB), output/173_flipkart_walmart_1_lakh_crore_thumb.png (1.59 MB, 810x1440,
      thumb_t 1.6, thumb_cut 0.67)
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/173_flipkart_walmart_1_lakh_crore/final_steps.sh, then python3 make_meta.py 1.6 0.67 and
tools/film_spec.py. make_score.py merges the bench sounds (book drops, glints, swatch ticks) into audio/sfx.wav
(build_sfx's own output is kept as audio/sfx_base.wav). audio/medium_check.py is a copy of 172's (123's) script.
NOTE for other films: 172's make_score.py has the same 16-bit/24-bit bug (its audio/sfx.wav is 62.76 s, 16-bit,
peak 1.0): its shipped mix likely carries noise bursts. Not touched (other film).
