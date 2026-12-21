# 119_sp500_top10: state (resume from here)

Remake of 072_sp500_top10 ("How Much of the S&P 500 Is Just 10 Stocks?"). Pillar markets, USD, global viewer. Airs Wed
30 Dec 2026 22:30 IST (noon ET). No new research: facts.py copies the old spec's SPY constants, source comments and
asserts; every on-screen string is pinned there.

## Look: THE LOG YARD AT DUSK
The back wall of a timber yard, a crib of old creosoted bridge timbers laid on their sides (make_board.py: 512 world px
per timber, staggered butt joints, long checks, raised weathered grain, spike heads bleeding rust). A yellow steel log
rack holds 500 logs seen END ON, one per company: the AREA of a log's end = its weight in the index (stack.py). The ten
biggest are freshly bucked (bright ends) and ringed in fluorescent-orange marking paint; their names and weights are
written on their ends in black marker as they are spoken. Headings and figures are sprayed on the timbers (Teko, white
and fluorescent orange, overspray + paint dots). Other clusters: a $100 log on wall brackets bucked at 38.5% of its
length; two dial crane scales on a yellow beam (Apple's log in a choker chain vs the 237 smallest logs strapped in one
bundle); a clipboard tally sheet on a spike with red lumber crayon. Not used before: no logs / timber yard / crane
scales / spray marking in any film.

## What is to scale (stack.py, said on screen and in the description)
- The ten biggest logs: end area = SPY weight (Nov 30, 2026). The 490 others: their total area = 100% - top 10 - ~0.13%
  cash; the 237 smallest total = 8.0975%; no. 11 = 1.3507%; no. 263 = 0.0618%. Each small log's own size between those
  anchors is ILLUSTRATIVE (a smooth curve solved to hit the sums). On screen under the rack on lines 3-4: "LOG END AREA =
  WEIGHT IN THE INDEX / TOP 10 TO SCALE · THE OTHER 490 ILLUSTRATIVE".
- The equal cord (line 2): 500 equal ends, the same total area. The bundle on the scale (line 10): the same 237
  smallest ends, packed in a circle (air between them makes the bundle's outline a little wider than Apple's log).
- The crane dials have no numbers; full scale = 10% over 270 degrees, so the two needles are honest (8.14 vs 8.10:
  almost the same angle).

## Script (14 lines, 123 spoken words, one line per take, 43.6 s) -- see script.json
1 Ten companies are over 38% of the S&P 500. / 2 If all 500 were equal, those ten would be just 2%. / 3 Why? It's
weighted by market value. / 4 Bigger company, bigger slice. / 5 Apple alone is about 8%. / 6 Nvidia and Microsoft:
almost 6% each. / 7 Then Alphabet, Amazon, Broadcom, Meta, Tesla, Eli Lilly and Berkshire Hathaway. / 8 Put in $100:
about $38.50 goes to those ten. / 9 The other 490 share the rest. / 10 The twist: Apple alone outweighs the 237 smallest
companies combined. / 11 So your fund rides heavily on a few giants. / 12 Still diversified, just not equally. /
13 Check your fund's top 10 holdings before assuming it's evenly spread. / 14 Five hundred names, but ten carry the
weight. (loops into 1)

## Progress
- [x] facts.py (old constants + asserts + every string), script.json, meta.json (old title 42 chars; description
      ~2.4 KB; 9 tags; 6 localizations from the old spec + a not-advice sentence), photos.json (no photos: all drawn)
- [x] fonts/: spray/spraym = Teko 600/500, mark = Caveat 700 (static instances), lab/labb = Saira Condensed
      SemiBold/Bold, cond = Bebas Neue (captions), hand = Homemade Apple (kit default, unused)
- [x] voice (Chatterbox, 21 Dec): small.en 14/14 word for word. medium.en beam 5: all word for word except line 6
      ("Nvidia" heard as nothing / "and video", p 0.21). Line 6 respelled "En-vidia" in spoken (caption text keeps
      Nvidia) and re-voiced alone (--only T06_two, KEEP_TAKES=1 voice): small.en and medium.en now both hear "NVIDIA"
      (p 0.69 / 0.55). voice_check.json line 6 shows 0.67 only because "En-vidia" tokenises differently from "NVIDIA".
      First-round files kept in scratch (voice_check_round1.json, voice_check_medium_round1.json, T06_two_round1.wav).
- [x] word_times.py after the re-voice -> audio/words.json
- [x] make_board.py, stack.py, scene.py; 5 rounds of probes + strips of all 11 moves (out/probe deleted after)
- [x] final #1 (21 Dec): 22 frames + close crops of out/final_captions.mp4 checked (top text >= 7 % at rest, nothing
      readable cut at an edge, caption band plain timber, labels of the ten fade before they could be cut, figures land
      whole, placeholders until spoken). Loop seam blurred mean diff 1.31/255, p99 4. medium.en beam 5 on all 14 line
      clips: word for word (audio/voice_check_medium.json). Whole mix small.en beam 5: word for word except "though
      your fund" for "So your fund" (line 11): small.en AND medium.en heard "though" in the mix but "so" on the line
      clip; cause: a full-level auto whoosh (C -> A whip) on the "S". Fixed: auto whooshes replaced by softer ones
      (gain <= 0.42) 0.22 s earlier, the C -> A whip starts 0.17 s earlier; marker cues on the ten softer.
- [x] final #2 (43.55 s): 24 frames + close crops of out/final_captions.mp4 checked (same as #1, clean). Loop seam
      blurred mean diff 1.31/255, p99 4. Whole mix small.en AND medium.en beam 5: word for word ("So your fund" now
      heard right; medium writes "3850" for "thirty-eight fifty", number formatting only). Transcripts in
      scratch/119/mix2_transcripts.txt.
- [x] credits.md (hand-written, copied from scratch/119/credits.md after `final`), fonts/LICENSES.txt
- [x] film_spec.py -> pipeline/specs/119_sp500_top10.json, output/119_sp500_top10.mp4 (90.2 MB),
      output/119_sp500_top10_thumb.png (1.85 MB, 810x1440; thumb_t 0.9; thumb_cut 0.67 tried: streaky fake board
      above and below the hook, so 1.0). upload.build_body() description: 2,670 bytes.
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 21 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column XL=-2450: A hook + pile (lines 1-7, 11-12, 14 and the loop), B the $100 log (8-9) below it.
Right column XR=2450: D the tally board (13) beside A, C the crane scales (10) beside B.
Camera: A frame 0 -> cord (2) -> back (3) -> whole pile + key note (4) -> Apple (5, anchored so the rack beam is under
the band) -> Nvidia + Microsoft (6) -> group Alphabet/Amazon/Broadcom -> group Meta/Tesla/Lilly/Berkshire (7, zoom 1.6)
-> B -> C -> A wide (11-12; the 490 others dim, then a ripple of light) -> D -> A frame-0 key (the last 0.6 s hold it).
Labels of the ten fade when the camera moves on (so none is ever cut by the frame edge) and all come back on line 11;
all fade on line 13 so the loop frame equals frame 0.

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/119/ (tools/sheet.py, edgecheck.py
  (Spray items), frames.py; v6test.py = the line-6 spelling test)
- Do NOT upload / schedule / commit. pipeline/remake_queue.json not touched. Old spec 072 only read, never run.
- Textures tiled with drawImageRect (tile_rect); never image shaders.
