# 121_ipl_money: state (resume from here)

Remake of 057_ipl_money ("How Does the IPL Make Money? The $6.2 Billion Answer"). Pillar business, India story told
for a global viewer (₹ crore AND $, $ at each deal's rate). Airs Thu 31 Dec 2026 18:30 IST (8 AM ET). No new
research: facts.py copies the old spec's constants, source comments and asserts; every on-screen string is pinned there.

## Look: THE OLD SCOREBOARD
The face of a hand-operated cricket scoreboard at dusk (make_board.py: horizontal tongue-and-groove timber boards
painted deep scoreboard green, worn and chipped to grey timber, nail rows, rust bleeds, rain streaks). Fixed labels
are sign-written in cream enamel (Khand); every figure is hung on dark steel NUMBER PLATES (Oswald numerals) that
drop into empty slots on their hooks on the spoken word (the empty slots are the placeholder; ₹ / $ and CR / B / M are
painted beside the slots); cream NAME BOARDS slide along steel rails (IPL, TATA IPL, BCCI, TEAMS, ROYAL CHALLENGERS
BENGALURU); hinged FLAPS flip over; OPERATOR'S WINDOWS slide their shutters up on the two credited photos; marquee
BULBS chase; painted arrows; TALLY PLATES in two rows are the bar chart (one plate = ₹2,000 crore).
Not used before: no scoreboard, plates or painted timber board in any film (106-120, L022-L025 checked).

## Script (13 lines, 122 spoken words, 40.4 s, one line per take) -- see script.json
1 $6.2 billion. Just to show five seasons of cricket. / 2 That's the IPL, India's top cricket league. / 3 In rupees,
that's over 48,000 crore, for TV and streaming. / 4 Almost three times the previous deal. / 5 Why? Huge crowds
watch, and advertisers pay to reach them. / 6 Then Tata pays to put its name on it. / 7 ₹2,500 crore, about $300
million, over five seasons. / 8 Now the twist: that money goes to India's cricket board first. / 9 Teams get a share,
plus their own sponsors and ticket sales. / 10 In March, a deal valued Bengaluru's team at about $1.8 billion. / 11 The
lesson: own what millions want to watch, / 12 and sell access to it. / 13 That's why broadcasters paid... (loops into 1)

## Layout (scene.py)
Left column (x = XL, going down): A hook (frame 0 + loop), B IPL + stadium window (2), C ₹48,390 CR + tally rows
(3-4), D why + crowd window (5). Right column (x = XR, going UP): E Tata (6-7) level with D, F money flow drawn upward
(8-9: TV + STREAMING and TATA -> BCCI -> TEAMS), G Royal Challengers Bengaluru (10), H lesson (11-12) level with A.
A painted header across the top: HOW DOES THE IPL MAKE MONEY? Camera snakes down the left, across, up the right,
then line 13 pulls back over the whole board and pushes left into the frame-0 key of A (last 0.6 s held).

## Progress
- [x] facts.py (old asserts + date checks + every string shown), script.json (+ fact_notes), photos.json (P01 IPL
      stadium, P02 World Cup 2015 crowd; both CC BY 2.0; illustrations listed), fonts/ + LICENSES.txt
- [x] voice tests in scratch (vtest/, vt2/): "crore", "rupees", "IPL" (plain; "I-P-L" also heard as IPL), "Tata",
      "Bengaluru", "broadcasters" all heard right by small.en and medium.en
- [x] voice (Chatterbox, 24 Dec): 13 lines, 40.43 s, small.en 1.00 on every line at the first seed; medium.en beam 5
      (audio/medium_check.py -> audio/voice_check_medium.json) 1.00 on every line. Both models dropped the soft leading
      "and" of line 12; re-voiced as "And sell access to it." (seed 12002, tested in scratch vt3/ with 4 variants; both
      models now hear "and sell access to it."), take swapped in, KEEP_TAKES=1 voice (40.57 s), word_times re-run.
      Round-1 take of line 12 kept in scratch vt3/T12_sell_round1.wav.
- [x] word_times.py -> audio/words.json
- [x] make_board.py (board.png, plate.png, wood.png), scene.py; probes of every line (4 rounds), strips of every
      move (A->B, B->C, C3->C4, C->D, D->E, E->F, F8->F9, F->G, G->H, pull-back + push), edgecheck clean
- [x] meta.json (old title 52 chars, description 2,155 bytes before upload.py's credit block, 10 tags, 6
      localizations <= 57 chars, thumb_t 0.1, thumb_cut 1.0)
- [x] final #1 (413 s render + 101 s captions): 27 frames of out/final_captions.mp4 checked; loop seam blurred mean
      diff 1.21/255 (grain only). Fixed after it: line 12's voice (above). Board chips toned down before it.
- [x] final #2 (417 s + 111 s captions, 40.57 s): 28 frames + full-res crops of out/final_captions.mp4 checked (top
      text >= 7 % at rest, caption band plain board, nothing right of 88 % / left of 5 %, figures land whole, empty slots
      until spoken); seam blurred mean diff 1.21/255. Whole mix, small.en beam 5: word for word (incl. "and sell").
      Fixed after it: name-board text kept clear of the end bolts (TV + STREAMING), window shutters drawn as planks
      (they read as an empty black hole).
- [x] final #3 (398 s + 105 s captions, 40.57 s, 1080x1920, 1217 frames): 30 frames of out/final_captions.mp4 + crops
      checked; edgecheck 0 issues; loop seam blurred mean diff 1.21/255, p99 4 (grain only).
- [x] credits.md (hand-written, copied from scratch/121/credits.md AFTER `final`, which overwrites it)
- [x] film_spec.py -> pipeline/specs/121_ipl_money.json, output/121_ipl_money.mp4 (101.8 MB), output/121_ipl_money_thumb.png
      (1.72 MB, 810x1440, thumb_t 0.1 = the hook, looked at: $6.2B / THE RIGHT TO SHOW / 5 SEASONS / OF CRICKET read
      on a phone; thumb_cut 1.0). upload.build_body() dry run (nothing uploaded): description 2,751 bytes.
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 24 Dec 2026 (not uploaded, not scheduled, not committed: the voice takes in audio/ are NOT in git yet).

## Notes
- Scratch: /tmp/claude-0/s/304593061043/scratchpad/121/ (fonts/, pylib/ fontTools for static font instances, vtest/,
  vt2/, vt3/ voice tests, tools/ sheet.py edgecheck.py frames.py seam.py mixcheck.py, credits.md)
- No shared tool was changed.
- Do NOT upload / schedule / commit. Old spec 057 only read, never run.
- Textures tiled with drawImageRect (tile_rect); never image shaders.
