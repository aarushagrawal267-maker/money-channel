# 181_pixar_10m_to_7_4b: FINISHED (29 Dec 2026)

NEW topic (pillar case_study, currency USD). Airs Thu 21 Jan 2027 06:30 IST (Wed 20 Jan, 8:00 pm ET).
Brief: /tmp/claude-0/s/304593061043/scratchpad/brief181.txt. Scratch: /tmp/claude-0/s/304593061043/scratchpad/181/.
Not uploaded, not scheduled, not committed.
Title: "Steve Jobs Bought Pixar for $10M. Disney Paid $7.4 Billion" (58 characters; the working title).
Length 42.3 s (final_captions.mp4, 1270 frames), 123 spoken words, 12 lines.

## Look: THE BLOCK CORNER AT BEDTIME
A child's playroom floor seen from straight above at night: wide old pine floorboards in cool moonlight with warm
night-light pools, a braided rag rug, natural maple building blocks with carved painted shapes, loose crayons; every
word written in wax crayon (white, the accent sky-blue; red only for STRUGGLED). TRUE SCALE: 1 block = $10 million (1986): line 10 starts
close on the one block and rises over 740 blocks (37 x 20) = $7.4 billion.

## Research (29 Dec 2026): see facts.py docstring
- Disney release 24 Jan 2006 (primary; $7.4B all-stock, 2.3 shares, Jobs 50.6%); CBS/AP 24 Jan 2006 (largest
  shareholder; Toy Story 1995 first fully computer-animated feature); Disney 2007 proxy (SEC DEF 14A, 12 Jan 2007:
  138,000,004 shares at the close 5 May 2006; 6.7% as of 8 Jan 2007); AFP via Phys.org 7 Oct 2011 ($10M, 1986);
  The Register 6 Oct 2011 citing WSJ ($5m to Lucas, $5m into the company); IEEE Spectrum (Alvy Ray Smith) 3 Aug 2021
  (plan to sell Pixar Image Computers; failing hardware); Pixar timeline (about 40 people; Toy Story 22 Nov 1995);
  Pixar 10-K405 31 Mar 1997; oscars.org 61st Academy Awards (Tin Toy).
- Dropped/replaced: CNN Money lead (404) -> Disney release + AP; NYT 1986 reprint (410) -> Pixar's "about 40
  people"; HISTORY.com has no 7% -> proxy 6.7% (Jan 2007). Lucas's $30m ask not used.

## Progress
- [x] research, facts.py (asserts), make_script.py -> script.json (123 words, 12 lines, 5 takes); beats lint 0
- [x] voice (Chatterbox, all takes, 42.34 s): small.en 1.00 on every line; medium.en beam 5
      (audio/voice_check_medium.json) 1.00 on every line, every number heard right ($7.4 billion, 2006, 20,
      $10 million, 1986, 1995, 138 million, 740) -> VOICE FROZEN; word_times.py -> audio/words.json
- [x] fonts (Fredoka 700/600/500 instances; fonts/LICENSES.txt), make_board.py, scene.py, make_score.py,
      make_meta.py, final_steps.sh
- [x] probes p1-p6 + strips of every move (scratch 181/): fixed red-on-orange contrast (accent now sky-blue crayon,
      red only for STRUGGLED; night layer under the crayon), the block peeking at the top in line 3 (line 3 frames
      the whole column), G8 rows cut at the top in line 9 (they fade at L(9)), the field 37 x 130 too wide (pitch
      100), the lesson's arrow glyph missing in Fredoka (a crayon arrow), wipes showing part of a number ("$1" of
      $10 MILLION; digit rows now appear a whole word at a time); edge audit (scratch 181/tools/edges.py) 0 issues
- [x] sound: mix -15.0 LUFS, music stem -33.0 LUFS, noise_scan 0/169 on audio/mix.m4a
- [x] final #1 (1270 frames, 370 s render): 30 frames (scratch 181/fin1_a/b.jpg) + crops (crops1.jpg). Found: wax-skip
      gaps breaking thin crayon strokes (star, capsule) -> an unmasked core under every mark, ticket and the pie
      ring; the 0.3 ticket label crossing the cut line -> centred on the ticket. Test thumbnail (t 1.2, cut 0.665) reads.
- [x] final #2 (1270 frames, 327 s): 30 frames (scratch 181/fin2_a/b.jpg) clean; noise_scan 0/168 on
      final_captions.mp4; mix -15.0 LUFS, music stem -33.0 LUFS; loop seam 3.06/255 mean (grain only); edge audit
      0 issues; every figure from facts.py, each lands on/after its word (dashed crayon blanks before; rows with
      digits are written a whole word at a time)
- [x] thumbnail: thumb_t 1.2, thumb_cut 0.665 (hook re-centred); 810x1440, 1.76 MB
- [x] film_spec.py -> pipeline/specs/181_pixar_10m_to_7_4b.json, output/181_pixar_10m_to_7_4b.mp4 (90.5 MB),
      output/181_pixar_10m_to_7_4b_thumb.png
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 + final_captions.mp4 kept

To rebuild sound + film: films/181_pixar_10m_to_7_4b/final_steps.sh (it deletes audio/sfx_base.wav itself), then
python3 make_meta.py 1.2 0.665 and tools/film_spec.py. make_score.py merges the small sounds into audio/sfx.wav
(24-bit, round-trip asserted). audio/medium_check.py is a copy of 123's. No shared tool was changed. Commit
audio/takes, audio/*.json, narration and fonts/ so the frozen voice survives.
Check: the title says "$10M" (AFP / The Register: a $10m deal); the film says "about $10 million, half to Lucasfilm,
half into the company" and notes Jobs later put in millions more (AFP). 6.7% is Disney's own proxy figure as of
Jan 2007 (the lead's 'about 7%' had no source on the HISTORY page).
