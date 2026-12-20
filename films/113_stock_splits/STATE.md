# 113_stock_splits: state (resume from here)

Remake of 071_stock_splits ("Does a Stock Split Make You Richer? Nvidia's 10-for-1"). Pillar markets (how markets
work), USD, global viewer. Airs Mon 28 Dec 2026 22:30 IST (noon ET). No new research: facts.py copies the old spec's
constants, source comments and asserts; every on-screen string is pinned there.

## Look: THE BROKER'S WINDOW AT NIGHT
A tall old leaded window seen from inside after dark (make_board.py: diamond quarries of thick dark antique glass,
smoke / umber / a little olive and wine, in grey lead cames with soldered joints, a street lamp glowing through in
soft patches). The sign-writer's gold leaf (Playfair Display SC, outlined and shaded) is the type on the dark glass;
the things that matter are LIT panes of cathedral glass (amber = shares, green = value / same, opal = labels,
smoke = what is not the measure) with dark grisaille paint (Big Shoulders Display) on them. A split is the leading:
new lead cames are run across a lit pane and soldered, cutting it into ten pieces of the same glass. The company
is a clear-glass window looking out on the NVIDIA sign (photo, CC BY 2.0): its six panes are each cut into ten,
the view does not change. Not used before: no leaded / stained glass in any film (110 was indigo tiles, 097 an LED
wall, 094 green security paper).

## Script (13 lines, 122 spoken words, one line per take) -- see script.json
1 Does a stock split make you richer? / 2 In June 2024, Nvidia split its stock 10-for-1. / 3 Every share you held
became ten. / 4 One share closed Friday at $1,208.88. / 5 Split ten ways, that's $120.89 each. / 6 Monday, it
opened near $120. / 7 Same window, just more panes. / 8 You own the same share of the same company. / 9 Share
count: about 2.5 billion became 25 billion. / 10 Total value? About $3 trillion, before and after. / 11 Even the
dividend split: 10 cents became 1 cent. / 12 Why split? Nvidia said: to make stock ownership more accessible to
employees and investors. / 13 Judge a stock by the value of the business, not its price per share. (loops into 1)

## Progress
- [x] facts.py (old asserts + calendar + checks of every string shown), script.json (+ fact_notes), photos.json (P01
      NVIDIA sign, willbuckner CC BY 2.0, crop so the logo + wordmark sit in one pane), fonts/ + LICENSES.txt,
      meta.json stub, make_board.py (quarry / amber / opal / green / smoke / sheen)
- [x] voice (Chatterbox, 20 Dec): 13 lines, 41.46 s; build check (small.en) 1.00 on 12 lines, line 9 0.89 (number
      formatting only: "2.5 billion"). word_times.py -> audio/words.json
- [x] medium.en beam 5 check (audio/medium_check.py -> audio/voice_check_medium.json): every line, number and name
      heard right ("Nvidia", "10-for-1", $1,208.88, $120.89, 2.5 / 25 billion, $3 trillion, 10 cents / 1 cent;
      line 6 "one twenty" written "1.20" by medium, "120" by small.en: the audio is right). No re-voice needed.
- [x] scene.py; probes of every line + strips of every move (3 rounds). Fixes: frames of the lower parts of C and B
      re-boxed so nothing sits cut at the top (C lines 3-5 one box from the title, line 6 the whole of C, the window
      box from B's top, the table moved 950 below the strip); ticker label in two lines (it ran into $120.37);
      shorter disclaimer; unlit panes a little brighter (dim 0.2); window cuts start after the camera lands.
- [x] final render #1 (3 min 29 s + 64 s captions): 31 frames + close crops of out/final_captions.mp4 checked. Fixed:
      the camera left the window and the table before their lines ended (hold keys at E(8) + 0.12, E(10) + 0.1, so no
      row glides through the top while it is read); line 12 had 2.4 s with nothing new (NVIDIA'S REASON: now lands
      on "said"); unused fonts removed.
- [x] final render #2: 40 frames + close crops checked (top text >= 11 % on the hook, >= 8.5 % elsewhere at rest,
      nothing right of 88 % or left of 5 %, caption band empty, no cut words except mid-whip blur, no colliding
      labels, placeholders until spoken, prices swapped never rolled). Loop seam: blurred mean diff 1.07/255, p99 4.
- [x] meta.json (title 53 chars = the old title, description 2,267 bytes, 10 tags, 6 localizations <= 59 chars,
      thumb_t 0.5 = the clean hook frame before any glint, thumb_cut 1.0: the quarry pattern would show a seam)
- [x] film_spec.py -> pipeline/specs/113_stock_splits.json, output/113_stock_splits.mp4 (94.9 MB),
      output/113_stock_splits_thumb.png (1.66 MB, 810x1440, looked at: reads on a phone)
- [x] credits.md (photo + drawn items + fonts + voice), photos.json illustrations
- [x] intermediates deleted (out/chunks, out/burn, out/probe); out/final.mp4 + out/final_captions.mp4 kept

DONE 20 Dec 2026 (not uploaded, not scheduled, not committed).

## Layout (scene.py)
Left column XL=-2300: A hook (0..4238, frame 0 + loop), I the lesson (5388..7856), H why split (9006..11403).
Right column XR=2300: C one share (-6561..-1150), B NVIDIA header + window + table (0..8445), G dividend roundel
(9595..13291). Camera: A -> B -> up to C (lines 3-6) -> B window (7-8) -> B table (9-10) -> G (11) -> left to H (12)
-> up to I (13) -> up onto the frame-0 key of A (the last 0.6 s hold it frame by frame).

## Notes
- Scratch: /tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/113/
- Do NOT upload / schedule / commit (caller does it). pipeline/remake_queue.json status not touched.
