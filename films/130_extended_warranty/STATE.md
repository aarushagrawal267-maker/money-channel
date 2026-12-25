# 130_extended_warranty: state (resume from here)

Remake of 061_extended_warranty ("Are Extended Warranties Worth It? Why Stores Push Them"). Pillar financing_traps
(remake_queue; the brief's "money traps"), USD, global viewer. Airs Sun 3 Jan 2027 18:30 IST (8 am ET), after the
holiday shopping and returns season ("Holiday buys?" in line 11). No new research: facts.py copies the old spec's
constants, source comments and asserts unchanged (only its print moved under __main__); every on-screen string is
pinned there.

## Look: THE FORTUNE TELLER'S TABLE
A fortune teller's long table at a night fair, seen from above: plum crushed-velvet cloth with sparse gold-thread
stars, pillar candles with warm pools of light, and a crystal ball on a brass stand glowing violet. The ball is FEAR:
it shows the future the seller wants you to see (a hazy vision of a TV, from the one real photo). A spread of 100
small fortune cards, each with a little TV, shows the risk at true scale: 5 turn over cracked (real), then the ball
rolls across the table and lights 8 more violet (felt: 13 in 100). Gold-thread embroidery stitches the way from one
cluster to the next. Colours: candle cream / gold (type, the profit), violet (fear), red (real breakage). Fonts: Rye
(sign-painter headings), Alfa Slab One (figures), Antonio Bold / SemiBold (labels, notes), Bebas Neue (captions).
Not used before: no fortune teller / crystal ball / tarot / candle / velvet-cloth table world in films 077-129,
L018-L026 (STATE.md + scene.py grepped for fortune, crystal, carnival, tarot, velvet, magnif, briefcase, midway:
only L024's navy velvet under a coin, which is a different world).

## Script (13 lines, 124 spoken words, one line per take) -- script.json (written by scratch 130/make_script.py)
1 TV warranties: estimated profit up to 73%. Who keeps it? / 2 Researchers tracked about 45,000 sales of electronics. /
3 Warranties added about a quarter to the price. / 4 Televisions broke only 5 to 8% of the time. / 5 Real risk: 5%. Buyers
acted like 13%. / 6 That's the catch: you're paying for fear, not repairs. / 7 The store keeps it: one study estimated
margins up to 73%. / 8 Consumer Reports: big appliance warranties average $126. / 9 The FTC notes your maker's warranty
may cover the same repairs. / 10 Usually, skip it, and put that money in a repair fund. / 11 Holiday buys? Check your
credit card: some add warranty coverage. / 12 No savings for repairs? Then it can make sense. / 13 Otherwise, keep that
profit in your pocket. (loops into 1)

## Progress
- [x] facts.py, script.json (+ fact_notes), meta.json skeleton, photos.json (P01 tv_remote_hand, espensorvik,
      CC BY 2.0, cropped to the top 80 % so the remote's maker logo is cut off), fonts/ (sign, fig, noteb, note);
      beats lint 0 warnings
- [x] voice (Chatterbox, 25 Dec): first build 43.40 s; small.en and medium.en heard line 2 "electronics sales" as
      "electronic sales" and medium.en heard line 4 "TVs" as "TBs": both re-worded in spoken+text ("sales of
      electronics", "Televisions") and re-voiced (--only T02_study,T04_broke), then KEEP_TAKES=1 voice: 44.11 s.
      small.en (audio/voice_check.json, merged: lines 1, 3, 5-13 from the first run, 2 and 4 from the re-voice): 1.00
      on 11 lines; line 4 0.92 ("5-8%" drops the spoken "to"), line 9 0.85 ("FTC" for the spoken "F-T-C").
      medium.en beam 5 (audio/medium_check.py -> audio/voice_check_medium.json) on all 13 lines: word for word but the
      same two number/acronym formattings (4: 0.92, 9: 0.85). "warranty/warranties", "seventy-three percent",
      "Consumer Reports", "F-T-C" (heard FTC), "one hundred twenty-six dollars" (heard $126) all right. Voice FROZEN.
      word_times.py -> audio/words.json
- [x] make_board.py (velvet, stars, card, brass), scene.py; 3 probe rounds + strips of every move; edge check
      (scratch 130/tools/edgecheck.py, adapted): 0 issues at rest
- [x] make_score.py (D-minor waltz: plucked bass, reed organ, music box, drone; stops on "catch" until line 7;
      D major from line 10; Gm A7 back into Dm for the loop; 24 bars of 3/4 = the film), final_steps.sh
- [x] meta.json (scratch 130/make_meta.py: old title, old localizations with the French title shortened to 56 chars,
      old tags minus the retailer tag + "tv warranty", "repair fund"; description 2.2 KB; thumb_t 0.1, thumb_cut 1.0)
- [x] final #1 (411 s render + ~100 s captions, 44.10 s, 1323 frames): 27 frames of out/final_captions.mp4 checked
      (scratch 130/fin1a-b.png) + full-res crops (crops_top1.png: top text >= 7 %; crops_band1.png: caption band plain
      velvet); loop seam blurred mean diff 1.24/255, p99 4 (grain); mix -15.0 LUFS, peak -1.1 dBFS, ducked music
      -34.1 LUFS. Fixed after it: THE STORE now lands after the gold has filled (the fill was still crossing it); the
      $21 tag comes with the $126 (it showed for under a second) and both tag strings run off sideways (they crossed
      the prices); the extended card's title shows once it is nearly home (it slid in bare); the coins sit in a heap on
      the card's left (they covered SKIP); line 6 frames the whole spread (the rows were cut by the band) and the line-5
      labels fade before it; music +2.5 dB (--music-db -1.5)
- [x] final #2 (437 s render + ~100 s captions, 44.10 s video, 1080x1920, 1323 frames): 27 frames of
      out/final_captions.mp4 checked (scratch 130/fin2a-b.png): top text >= 7 % at rest, caption band plain velvet,
      edge check 0 issues (nothing readable cut at the edges / under the band at rest), placeholders until spoken,
      figures land whole, no near-empty stretch of 1.5 s; loop seam blurred mean diff 1.24/255, p99 4 (grain only);
      mix -15.0 LUFS, peak -1.5 dBFS, ducked music -31.6 LUFS; whole mix small.en word for word but number formatting,
      "FTC" and "average" heard as "averaged"
- [x] credits.md (hand-written, copied from scratch 130/credits.md AFTER final: final_steps' fetch_commons.py credits
      overwrites it)
- [x] film_spec.py -> pipeline/specs/130_extended_warranty.json, output/130_extended_warranty.mp4 (112 MB),
      output/130_extended_warranty_thumb.png (1.63 MB, 810x1440 after the tool's size cap, thumb_t 0.1, thumb_cut 1.0;
      0.67 compared (scratch 130/thumbs.png): it re-centres the hook but shows a step where the film's dark top band
      meets the board, so 1.0; read at 270x480: TV WARRANTIES / UP TO 73% / WHO KEEPS THE PROFIT?).
      upload.build_body() dry run (nothing uploaded): description 2,643 bytes, 10 tags
- [x] intermediates deleted (out/chunks, out/burn, out/probe, audio/mix_music.wav); out/final.mp4 +
      out/final_captions.mp4 kept

DONE 25 Dec 2026 (not uploaded, not scheduled, not committed: audio/takes and fonts/ are NOT in git yet).
To rebuild the sound or the film: final_steps.sh (= tools/film_build.sh final with make_score.py and
`mix_soundtrack.py --music audio/score.wav --music-db -1.5 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03
--music-eq-dip 4 --fade-in 0.02 --fade-out 0.02`), then copy credits.md back from scratch (or keep this one: the
final step's fetch_commons.py credits overwrites it) and run tools/film_spec.py. No shared tool changed.

## Layout (scene.py)
Columns XL/XR = -2300/+2300, rows R0..R4 = 0, 7600, ... 30400. Loop of clusters: A (XL,R3: ball, hook, lines 1 and
13) -> S (XL,R4: ticket roll, 45,000) -> Q (XR,R4: price tickets, 24%) -> G (XR,R3: 10x10 TV cards, lines 4-6; the
ball rolls A -> G on line 5) -> M (XR,R2: margin ticket, 62-73%) -> CR (XR,R1: price tags $126/$21) -> FTC (XR,R0:
two warranty cards) -> FUND (XL,R0: SKIP stamp, coins, tin) -> CARD (XL,R1: gift, plain card) -> FAIR (XL,R2: flip
card) -> wide over rows R2-R3 while the ball rolls home -> A = the frame-0 key (last 0.6 s held frame by frame, the
handheld wobble cancelled, as 128/129). Gold thread stitched between neighbours; 13 candles in the gaps.

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/130/ (make_script.py, make_meta.py, load.py, credits.md, fonts/,
  tools/ = review tools adapted from 128/129: edgecheck.py (rewritten for this scene's items), frames.py, sheet.py,
  seam.py, mixcheck.py, thumbtest.py; voice_check_v1.json / medium_v1.json = the first voice build's checks)
- Old spec 061 only read, never run as is. Do NOT upload / schedule / commit.
